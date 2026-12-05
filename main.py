"""
无畏契约 AI 设置助手 v4.2
========================
v4.1 基础上的修复包（真机反馈，见 v4-audit.md v4.2 节）。要点：
  - 识别翻页上限 20 -> 100（v4.1 砍到 20 后翻不到底），等待 0.3 秒 -> 0.1 秒
  - F9 全局停止（GetAsyncKeyState 轮询，不装钩子）+ 界面“停止 (F9)”按钮
  - 套用校验误报修复：回读带子读不到时整屏兜底、读到值不符时 0.8 秒后重试一次
  - 自动开设置：Esc/点“设置”/点主菜单齿轮三路 + 重试，任何界面都能开
  - 键位点按录入：点格子进入录入态，按一下按键/鼠标即录入（Esc 取消、Delete 清空）
  - 双槽位：一个键位两格（主|副），识别/界面/套用全链路
  - 预设文件：保存预设… / 读取预设…（.json）
  - 界面改版：现代化简约（近黑 + 毛玻璃卡片 + 胶囊按钮，强调色仍为 #FF4655）
  - 默认空白：没有任何默认值；没识别上、没改过的项，应用时一律不碰、不写
  - 三态档案：每项只有 已识别 / 已修改 / 未知 三种状态；未知项在界面显示空白 +“未识别”
  - 特工档案：键位按档案分桶存储，应用时先切档案再套用，绝不跨档案
  - 识别：预处理两档、多轮投票、字典约束匹配、按类型解析值、系统翻页到底（画面哈希判定）
  - 应用：滑条“输入数字优先、拖动兜底、回读校验、重试微调”；下拉点开枚举选项；开关亮度判定选中态
  - 游戏检测：进程在就直接应用；打不开设置界面时报“请打开设置界面”，不再误报“打开游戏”
  - 速度：识别用“先连拍截图、再并行 OCR”，分段计时；硬预算：识别+套用端到端 ≤60 秒；
    快速模式（≤10 项改动、模型预热、不枚举下拉）争取 ≤30 秒（约 26 秒）。
    44 个下拉完整枚举单独跑（2–3 分钟），不计入 60 秒预算
  - 不读游戏内存、不改游戏文件，只模拟鼠标键盘，和人手动改设置完全一样
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
import time

APP_DIR = os.path.dirname(os.path.abspath(__file__))
PROFILE_FILE = os.path.join(APP_DIR, "我的设置.json")
PROFILE_BACKUP = os.path.join(APP_DIR, "我的设置.v3.1备份.json")
LOG_FILE = os.path.join(APP_DIR, "运行日志.txt")
sys.path.insert(0, APP_DIR)
from settings_data import (  # noqa: E402
    SETTINGS_DEF, BY_ID, BY_CN, TAB_ORDER, CONTROL_SUBTABS, VIDEO_SUBTABS, AUDIO_SUBTABS,
    SPECTATE_SUBTABS, CROSSHAIR_SUBTABS,
    ALIASES, OCR_CONFUSIONS, OPTIONS, OPTIONS_EN, CONTROL_FORM, SLIDER_RANGES, KEY_EN_TO_CN,
    KEY_SEND, DEPENDENCIES, GATE_ORDER, KEY_VOCAB, KEY_EN_TO_CN_NOSPACE,
    NEVER_APPLY_IDS, NEVER_APPLY_REASON,
)

VERSION = 4
DEFAULT_PROFILE_NAME = "默认"  # 特工档案名：游戏内默认档案（不是设置默认值）

# ---------------- 配色（v4.2 现代化简约：近黑底 + 毛玻璃卡片 + 胶囊按钮；
# 强调色仍是游戏品牌红 #FF4655；v4.1 的 #0F1923/#ECE8E1 配色已替换） ----------------
BG = "#0A0A0C"        # 近黑背景（参考图等待页底色）
CARD = "#1A1A1E"      # 毛玻璃卡片底（略浅的深色面板）
CARD2 = "#202028"     # 卡片内高亮/选中行
BORDER = "#2A2A32"    # 卡片细描边（很细的浅色描边）
RED = "#FF4655"       # 品牌红（选中态、强调、主按钮）
TEXT = "#F5F5F7"      # 主文字（白色）
MUTED = "#9A9AA5"     # 次要文字（灰色）
GREEN = "#3DDC84"
WARN = "#FFC857"
ENTRY_BG = "#121216"  # 输入框底（比卡片再深一档）
BTN_BG = "#1C1C22"    # 次按钮：深色玻璃底
# --- 界面改版 token（ui-redesign）：只新增，不改上面 1:1 游戏配色 ---
# unslop：一条中性色阶 + 一个强调色；金色在 v4 界面里不存在，强调色是游戏品牌红 #FF4655，
# 按 unslop“保留真实品牌色”规则继续做唯一强调色；语义色只表意（绿=运行中，琥珀=待提交，红=出错）。
HAIRLINE = "#23232B"      # 细分隔线
HOVER = "#2A2A35"         # 悬停一步
RED_PRESSED = "#C93340"   # 主按钮按下态：比 RED 深一档（按下即时反馈）
BTN_PRESSED = "#26262E"   # 次按钮按下态：比 BTN_BG 深一档
BTN_DISABLED = "#3A3A44"  # 胶囊按钮禁用态底
ROW_MIN_H = 44            # 列表行统一最小高度（v4.2：留白拉大，36 -> 44）
# 字体系统（v4.2：Segoe UI 优先，Windows 自带；_resolve_ui_font 在无 Segoe UI 的
# 系统上回退到 Microsoft YaHei / TkDefaultFont；标题加大加粗）
FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_SECTION = ("Segoe UI", 12, "bold")
FONT_TAB = ("Segoe UI", 11)
FONT_BODY = ("Segoe UI", 10)
FONT_META = ("Segoe UI", 9)
FONT_BTN = ("Segoe UI", 10)
FONT_BTN_PRIMARY = ("Segoe UI", 11, "bold")
FONT_LOG = ("Consolas", 9)

ROW_H = 34            # 游戏内设置行高（1080p 下约 34px，供滚动量换算）

# Windows 子进程不弹控制台：exe 是 --windowed 打包、自身无控制台；tasklist / 游戏启动
# 若不用 CREATE_NO_WINDOW，每次起子进程都会闪出一个黑框（状态轮询每 5 秒一次，
# 等于一直闪）。Linux 下 subprocess 没有该常量，getattr 取 0（creationflags 在
# POSIX 上被忽略，无影响）。v4.1 修复：黑框每 5 秒弹一次（见 v4-audit.md）。
_CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def _sy(img_h, px1080):
    """把 1080p 下的纵向像素常数按图片高度缩放（分辨率自适应，v4.1）。
    行高随屏高线性缩放：1080p 下 34px 的行在 1440p 下约 45px、4K 下约 68px；
    直接写死 34px 会在高分辨率下裁不到整行。返回至少 1。"""
    return max(1, int(round(px1080 * img_h / 1080.0)))


def _sx(img_w, px1920):
    """把 1920 宽下的横向像素常数按图片宽度缩放（分辨率自适应，v4.1）。"""
    return max(1, int(round(px1920 * img_w / 1920.0)))

# 可识别项：除 5 个 action 入口（C02/C03/C04/A23/G33）与 1 个 mirror 集合（C41）外，共 292 项；
# 99% 验收分母为 292 项（最多错 2 项）。v4.1：C23/C34 已删除（链条图标不存在）。
RECOGNIZABLE_IDS = [d[0] for d in SETTINGS_DEF if d[6] not in ("action", "mirror")]
ACTION_IDS = [d[0] for d in SETTINGS_DEF if d[6] == "action"]

# ---------------- 日志与计时 ----------------
def log(msg):
    line = time.strftime("[%H:%M:%S] ") + msg
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass
    return line


class Timer:
    """分段计时：识别/套用各环节耗时（30 秒预算验收用）。"""
    def __init__(self):
        self.marks = []  # (stage, seconds)
        self._t0 = None
        self._stage = None

    def start(self, stage):
        self._t0 = time.time()
        self._stage = stage

    def stop(self):
        if self._t0 is not None:
            self.marks.append((self._stage, round(time.time() - self._t0, 2)))
            self._t0 = None

    def total(self):
        return round(sum(s for _, s in self.marks), 2)

    def report(self):
        return " | ".join(f"{s}:{v}s" for s, v in self.marks) + f" | 合计:{self.total()}s"


# ---------------- 三态档案存储 ----------------
# 文件格式 v4：{"version": 4, "active_profile": "<当前特工档案名>",
#   "agent_profiles": {"<档案名>": {"items": {id: {"value": str, "edited": bool, "conf": float}}}}}}
# 只有“已识别/已修改”的项才会出现在 items 里；未知项不存在 = 默认空白。
class ProfileStore:
    def __init__(self):
        self.data = {"version": VERSION, "active_profile": DEFAULT_PROFILE_NAME,
                     "agent_profiles": {DEFAULT_PROFILE_NAME: {"items": {}}}}
        self.load()

    def load(self):
        if not os.path.exists(PROFILE_FILE):
            return
        try:
            with open(PROFILE_FILE, "r", encoding="utf-8") as f:
                raw = json.load(f)
        except Exception:
            return
        if isinstance(raw, dict) and raw.get("version") == VERSION and "agent_profiles" in raw:
            self.data = raw
            return
        # v3.x 旧文件：值里混有软件默认值，不可信。备份后从空白开始。
        try:
            with open(PROFILE_BACKUP, "w", encoding="utf-8") as f:
                json.dump(raw, f, ensure_ascii=False, indent=2)
        except Exception:
            pass
        log("旧版设置文件已备份为 我的设置.v3.1备份.json（旧值含软件默认值，不可信），v4 从空白开始。")

    def save(self):
        with open(PROFILE_FILE, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def profile_names(self):
        return list(self.data["agent_profiles"].keys())

    def active(self):
        return self.data.get("active_profile", DEFAULT_PROFILE_NAME)

    def set_active(self, name):
        self.data["active_profile"] = name
        if name not in self.data["agent_profiles"]:
            self.data["agent_profiles"][name] = {"items": {}}

    def items(self, profile=None):
        p = profile or self.active()
        return self.data["agent_profiles"].setdefault(p, {"items": {}})["items"]

    def get(self, item_id, profile=None):
        """返回 (value, edited, conf)；未知项返回 (None, False, 0.0)。"""
        it = self.items(profile).get(item_id)
        if not it:
            return None, False, 0.0
        return it.get("value"), bool(it.get("edited")), float(it.get("conf", 0.0))

    def set(self, item_id, value, edited=False, conf=1.0, profile=None):
        """只写已识别/已修改的值；value 为 None 表示未知，不写入。"""
        if value is None:
            return
        self.items(profile)[item_id] = {"value": str(value), "edited": bool(edited),
                                         "conf": float(conf)}

    def mark_edited(self, item_id, value, profile=None):
        self.set(item_id, value, edited=True, conf=1.0, profile=profile)

    def forget(self, item_id, profile=None):
        self.items(profile).pop(item_id, None)


# ---------------- OCR 与匹配 ----------------
# ---------------- OCR 与匹配 ----------------
_STRIP_CHARS = set("()[]\"' ")


def _norm_text(s):
    """归一化：去空格/括号/标点空白，并做 OCR 易混字替换。"""
    s = str(s)
    for k, v in OCR_CONFUSIONS.items():
        s = s.replace(k, v)
    return "".join(ch for ch in s if ch not in _STRIP_CHARS and not ch.isspace())


def _lcs_ratio(a, b):
    """最长公共子序列占比（相对较短者）。"""
    if not a or not b:
        return 0.0
    m, n = len(a), len(b)
    prev = [0] * (n + 1)
    best = 0
    for i in range(1, m + 1):
        cur = [0] * (n + 1)
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                best = max(best, cur[j])
            else:
                cur[j] = max(prev[j], cur[j - 1])
        prev = cur
    return best / max(1, min(m, n))


def _lcs_len(a, b):
    """最长公共子序列长度。"""
    if not a or not b:
        return 0
    m, n = len(a), len(b)
    prev = [0] * (n + 1)
    best = 0
    for i in range(1, m + 1):
        cur = [0] * (n + 1)
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                best = max(best, cur[j])
            else:
                cur[j] = max(prev[j], cur[j - 1])
        prev = cur
    return best
# 全角标点也去掉（用码点写，避免字面量触发写入问题）
_STRIP_CHARS |= {chr(c) for c in (
    0xFF08, 0xFF09, 0x3010, 0x3011, 0x201C, 0x201D, 0x2018, 0x2019,
    0x00B7, 0x30FB, 0xFF1A, 0xFF1B, 0xFF0C, 0x3002, 0xFF01, 0xFF1F,
    0xFF0D, 0x2014, 0x005F, 0x002D)}


def match_name(text, candidates=None):
    """四级递进匹配：精确 -> 包含 -> 最长子串比 >=0.8 -> 别名。
    只认清单里的名字；匹配不上返回 None（绝不静默错认）。
    返回 (item_id, level, score)，level 越小越可信。
    第 2 级：中文名用子串；英文名必须按单词边界匹配（Back 不能匹配 Background），
    命中多个时取名字最长的。"""
    t = _norm_text(text)
    if not t:
        return None
    defs = candidates or SETTINGS_DEF
    # 1 级：精确
    for d in defs:
        if t == _norm_text(d[4]) or t == _norm_text(d[5]):
            return d[0], 1, 1.0
    # 2 级：包含
    # 中文名用子串；英文名要求是行首前缀（名字在左、值在右，OCR 常把值粘在名字后，
    # 如 Resolution1,920、BackS）或独立单词（Back 不能匹配 Background）。
    hits = []
    for d in defs:
        n = _norm_text(d[4])
        if len(n) >= 2 and (n in t or t in n):
            hits.append((len(n), d[0], 2, 0.95))
            continue
        en = _norm_text(d[5])
        if len(en) >= 4:
            if t.lower().startswith(en.lower()):
                hits.append((len(en), d[0], 2, 0.95))
            elif re.search(r"(?<![A-Za-z])" + re.escape(d[5]) + r"(?![A-Za-z])", text, re.I):
                hits.append((len(en), d[0], 2, 0.9))
    if hits:
        hits.sort(key=lambda h: (-h[0], h[2]))
        _, item_id, level, score = hits[0]
        return item_id, level, score
    # 3 级：最长公共子串比（中文名与英文名都试）。
    # 注意：分母必须用较长者——用较短者时任何短名都是长串的子序列（如 Back 是 Background 的子序列），
    # 会把“Limit FPS in Background”错认成 Back。命中多个时取分值最高、名字最长的。
    best = None
    for d in defs:
        for nm in (_norm_text(d[4]), _norm_text(d[5]).lower()):
            tn = t.lower()
            nn = nm.lower()
            if not nn:
                continue
            r = _lcs_ratio(tn, nn) * min(len(tn), len(nn)) / max(len(tn), len(nn))
            if r >= 0.6 and (best is None or r > best[2] or
                             (r == best[2] and len(nn) > best[3])):
                best = (d[0], 3, round(r, 3), len(nn))
    if best:
        return best[0], best[1], best[2]
    # 4 级：别名
    for d in defs:
        for alias in ALIASES.get(d[4], []):
            if t == _norm_text(alias) or (_norm_text(alias) in t and len(_norm_text(alias)) >= 2):
                return d[0], 4, 0.9
    return None


class OCRPool:
    """RapidOCR 池：每线程一个实例，并行跑多屏 OCR（30 秒预算的关键）。
    顺序模式回退：workers=1。"""
    def __init__(self, workers=4):
        self.workers = max(1, workers)
        self._local = threading.local()

    def _engine(self):
        eng = getattr(self._local, "ocr", None)
        if eng is None:
            from rapidocr_onnxruntime import RapidOCR
            # use_cls=False：游戏 UI 文字全是水平的，角度分类器每行都跑一次是纯开销；
            # 实测（test-shots/dignitas-general.png）关掉后词数相同（37/37），单屏略快。
            eng = RapidOCR(use_cls=False)
            self._local.ocr = eng
        return eng

    def ocr_image(self, img_arr):
        """img_arr: numpy RGB 数组。返回 [{text,x,y,w,h,conf}]（不过滤低置信度，调用方决定）。"""
        result, _ = self._engine()(img_arr)
        words = []
        if not result:
            return words
        for box, text, conf in result:
            if not text or not str(text).strip():
                continue
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]
            words.append({"text": str(text).strip(),
                          "x": int(min(xs)), "y": int(min(ys)),
                          "w": int(max(xs) - min(xs)),
                          "h": int(max(ys) - min(ys)),
                          "conf": float(conf)})
        return words

    def ocr_batch(self, img_arrays):
        """并行 OCR 一批图；返回与输入顺序对应的 words 列表。"""
        if len(img_arrays) <= 1 or self.workers <= 1:
            return [self.ocr_image(a) for a in img_arrays]
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=self.workers) as ex:
            return list(ex.map(self.ocr_image, img_arrays))


def enhance_image(pil_img):
    """第二档预处理：2 倍放大 + 灰度 + 对比度增强（小字糊的补救）。"""
    from PIL import ImageEnhance
    w, h = pil_img.size
    big = pil_img.resize((w * 2, h * 2), 3)  # LANCZOS
    g = big.convert("L").convert("RGB")
    return ImageEnhance.Contrast(g).enhance(1.6)


def cluster_rows(words, img_h):
    """按词中心 y 聚类成行。
    先拆分纵向合并的 tall box：OCR 有时会把多行纵向相邻的字合成一个高框
    （如 hupu-2 里 4 行的 开/关 被合成一个 241px 高的框），
    高 > 2.2×中位字高且含 >=2 字的框按字数纵向均分，每字按最近行中心归位。
    其余词按中心 y 聚类（容差 max(12, 中位字高×0.6)）。"""
    if not words:
        return []
    hs = sorted(w["h"] for w in words)
    med_h = hs[len(hs) // 2] if hs else 16
    tol = max(12.0, med_h * 0.6)
    normal, talls = [], []
    for w in words:
        if w["h"] > 2.2 * med_h and len(w["text"]) >= 2:
            talls.append(w)
        else:
            normal.append(w)
    rows = []
    for w in sorted(normal, key=lambda x: (x["y"], x["x"])):
        cy = w["y"] + w["h"] / 2
        placed = False
        for row in rows:
            if abs(cy - row["cy"]) <= tol:
                row["words"].append(w)
                row["cy"] = sum(x["y"] + x["h"] / 2 for x in row["words"]) / len(row["words"])
                placed = True
                break
        if not placed:
            rows.append({"cy": cy, "words": [w]})
    for w in talls:
        k = len(w["text"])
        for i, ch in enumerate(w["text"]):
            chy = w["y"] + (i + 0.5) * w["h"] / k
            best = None
            for row in rows:
                d = abs(chy - row["cy"])
                if best is None or d < best[0]:
                    best = (d, row)
            piece = {"text": ch, "x": w["x"], "y": int(chy - med_h / 2),
                     "w": w["w"], "h": int(med_h), "conf": w["conf"]}
            if best is not None and best[0] <= max(tol * 2.5, 40):
                best[1]["words"].append(piece)
            else:
                rows.append({"cy": chy, "words": [piece]})
    out = []
    for row in rows:
        out.append(sorted(row["words"], key=lambda x: x["x"]))
    out.sort(key=lambda r: min(w["y"] for w in r))
    return out


def normalize_key_value(text):
    """键位值归一：英文 -> 中文；组合键（Ctrl+Enter）保留 + 号；非法值返回 None。
    OCR 常把多词键名连成一个词（MouseWheelDown、LeftShift），故另备一份去空格小写查表。"""
    t = str(text).strip()
    if t in ("-", "—", "–", ""):
        return ""  # 未绑定：空值是合法状态，不是“没找到”
    # 组合键
    parts = re.split(r"\s*\+\s*", t)
    out = []
    for p in parts:
        p = p.strip()
        if p in KEY_VOCAB:
            out.append(p)
        elif p in KEY_EN_TO_CN:
            out.append(KEY_EN_TO_CN[p])
        elif p.replace(" ", "").lower() in KEY_EN_TO_CN_NOSPACE:
            out.append(KEY_EN_TO_CN_NOSPACE[p.replace(" ", "").lower()])
        elif len(p) == 1 and p.isalnum():
            out.append(p.upper())
        else:
            # OCR 易混修正：CtrI -> Ctrl（I 读成了 l）、Shlft -> Shift、Ctr1 -> Ctrl
            fixed = p.replace("I", "l").replace("1", "l").replace("0", "O")
            if fixed in KEY_EN_TO_CN:
                out.append(KEY_EN_TO_CN[fixed])
            elif fixed in KEY_VOCAB:
                out.append(fixed)
            elif fixed.replace(" ", "").lower() in KEY_EN_TO_CN_NOSPACE:
                out.append(KEY_EN_TO_CN_NOSPACE[fixed.replace(" ", "").lower()])
            else:
                return None
    return "+".join(out)


def _toggle_side_by_band(pil_img, row_y, x0, x1):
    """开关/双按钮行的整段亮度判定：取行带（y±10）每列中位亮度，
    亮度 > 50 的最长连续段即两个按钮的并排区域（按钮底色 60–135，行底约 30），
    段内左半/右半中位亮度一比，亮的一侧即选中态。
    比“词框采样”稳：不依赖 OCR 读到几个词，单字/无字行也能判；比“值区对半分”稳：
    只对按钮区域本身对半，不会被值区大片空白底色拉平。
    返回 ("left"|"right", 亮度差) 或 None（找不到按钮段/差值过小）。"""
    import numpy as np
    arr = np.asarray(pil_img.convert("L"))
    y = int(min(max(row_y, 0), arr.shape[0] - 1))
    y0, y1 = max(0, y - _sy(arr.shape[0], 10)), min(arr.shape[0], y + _sy(arr.shape[0], 11))
    x0 = max(0, int(x0)); x1 = min(arr.shape[1], int(x1))
    if y1 <= y0 or x1 - x0 < _sx(arr.shape[1], 100):
        return None
    band = arr[y0:y1, x0:x1]
    col_med = np.median(band, axis=0)
    # 15 列滑动平均去噪
    k = np.ones(15) / 15
    smooth = np.convolve(col_med, k, mode="same")
    bright = smooth > 50
    runs = []
    s = None
    for i, b in enumerate(bright):
        if b and s is None:
            s = i
        elif not b and s is not None:
            runs.append((s, i - 1))
            s = None
    if s is not None:
        runs.append((s, len(bright) - 1))
    if not runs:
        return None
    a, b = max(runs, key=lambda r: r[1] - r[0])
    if b - a < _sx(arr.shape[1], 100):
        return None
    mid = (a + b) // 2
    lb = float(np.median(smooth[a:mid + 1])) if mid > a else 0.0
    rb = float(np.median(smooth[mid:b + 1])) if b > mid else 0.0
    if abs(lb - rb) <= 8:
        return None
    return ("left" if lb > rb else "right", abs(lb - rb))


NUM_RE = re.compile(r"-?\d+(?:\.\d+)?")
HEX_RE = re.compile(r"#?[0-9A-Fa-f]{6}\b")


def _split_dual_key(right_words, img_w):
    """把名字右侧的词按值格分界切成主/副两格。返回 (主格词列表, 副格词列表)。
    v4.2 双槽位：游戏里每行键位是并排的两个格子。实测（cn-03/cn-30，1320 宽）：
    主格值中心约 0.459w、副格值中心约 0.624w，分界取中点 0.54w；
    0.70w 以外是右侧冲突提示文字（如“CapsLock已分配给…”），不是值，直接丢掉。
    不按最大间隔切分——值格左缘的重置图标（↻）常被 OCR 成字母（C/Q），
    图标与真值之间的间隔可能比两格之间的间隔还大，最大间隔法会把图标
    当成主格、把真值当成副格（实测 K10 步行被错切成 C|左 Ctrl）。"""
    main, sub = [], []
    for w in sorted(right_words, key=lambda w: w["x"]):
        cx = w["x"] + w["w"] / 2
        if cx < 0.54 * img_w:
            main.append(w)
        elif cx < 0.70 * img_w:
            sub.append(w)
        # cx >= 0.70w：右侧提示文字，丢掉
    return main, sub


def _parse_key_words(words):
    """从一格的词里解析出键名。返回规范键名（""=未绑定）或 None（解析不出）。
    值格左缘的重置图标（↻）常被 OCR 成杂字（C/Q），所以整格拼接失败时
    从左逐个丢词重试（图标总在值左缘）；再从右逐个丢词；最后逐词从右往左
    取第一个合法键。组合键（如“左 Ctrl+Q”）整格拼接即合法，优先命中。"""
    n = len(words)
    if n == 0:
        return None

    def _try(ws):
        if not ws:
            return None
        return normalize_key_value(" ".join(w["text"] for w in ws))

    v = _try(words)
    if v is not None:
        return v
    for i in range(1, n):
        v = _try(words[i:])
        if v is not None:
            return v
    for i in range(n - 1, 0, -1):
        v = _try(words[:i])
        if v is not None:
            return v
    for w in reversed(words):
        v = normalize_key_value(w["text"])
        if v is not None and v != "":
            return v
    return None


def _slider_geo_tol(item_id):
    """滑条手柄估算的容差：取 3 个最小刻度与量程 3% 的较大者。"""
    rng = SLIDER_RANGES.get(item_id)
    if not rng:
        return 0.3
    return max(3 * 10 ** -rng[2], 0.03 * (rng[1] - rng[0]))


def _slider_cross_check(item_id, val_str, conf, detail, pil_img, row_words, name_end_x):
    """滑条数字与手柄位置交叉校验（v4.5：灵敏度 1.00 常被 OCR 读成 7.00，
    在量程内、旧逻辑直接采信）。手柄位置是独立的几何证据：OCR 数字与手柄
    估算差出容差时，取手柄估算（detail 带“手柄位置校验”标记，供后续放大
    重读时只采纳与手柄一致的读数）。"""
    if pil_img is None:
        return val_str, conf, detail
    try:
        val = float(str(val_str).replace(",", ""))
    except (TypeError, ValueError):
        return val_str, conf, detail
    rng = SLIDER_RANGES.get(item_id)
    if rng is None:
        return val_str, conf, detail
    row_y = sum(w["y"] + w["h"] // 2 for w in row_words) / len(row_words)
    geo = find_slider_geometry(pil_img, row_y, name_end_x + 10,
                               pil_img.size[0] - _sx(pil_img.size[0], 20))
    if geo is None:
        return val_str, conf, detail
    tl, tr, hx = geo
    if tr <= tl:
        return val_str, conf, detail
    est = rng[0] + (hx - tl) / (tr - tl) * (rng[1] - rng[0])
    if abs(val - est) <= _slider_geo_tol(item_id):
        return val_str, conf, detail
    return (str(round(est, rng[2])), 0.6,
            f"手柄位置校验：OCR读{val_str}，手柄估算{round(est, rng[2])}")


def parse_row_value(item_id, kind, row_words, name_end_x, pil_img=None):
    """解析一行里名字右侧的值。返回 (value, conf, detail)。
    value=None 表示该行解析失败（不是“未绑定”）；未绑定返回 ("", conf)。
    v4.2：kind == "key" 时返回双值 "主|副"（副为空则只写主）。"""
    right = [w for w in row_words if w["x"] > name_end_x + 10]
    if kind == "key":
        if not right:
            return "", 0.9, "空值格=未绑定"
        img_w = pil_img.size[0] if pil_img is not None else 1920
        main_ws, sub_ws = _split_dual_key(right, img_w)
        v = _parse_key_words(main_ws)
        if v is None:
            return None, 0.0, "键位值不在词表: " + " ".join(w["text"] for w in main_ws)
        conf = main_ws[0]["conf"] if main_ws else 0.9
        if not sub_ws:
            return v, conf, "主绑定"
        v2 = _parse_key_words(sub_ws)
        if v2 is None:
            # 副格读错不丢主格：副按空处理（只记 detail，不判整行失败）
            return v, conf, "主绑定（副格无法解析: " + " ".join(w["text"] for w in sub_ws) + "）"
        if v2 == "":
            return v, conf, "主绑定"
        return v + "|" + v2, min(conf, sub_ws[0]["conf"]), "双绑定"
    if kind == "slider":
        if item_id in ("C11", "C44"):
            for w in right:
                m = HEX_RE.search(w["text"])
                if m:
                    return m.group(0).upper(), w["conf"], "HEX 颜色"
            return None, 0.0, "未读到 HEX 颜色"
        for w in right:
            m = NUM_RE.search(w["text"].replace(",", ""))
            if m:
                try:
                    val = float(m.group(0))
                except ValueError:
                    continue
                rng = SLIDER_RANGES.get(item_id)
                if rng and not (rng[0] - 1e-9 <= val <= rng[1] + 1e-9):
                    return None, 0.0, "滑杆值超出量程"
                return _slider_cross_check(item_id, m.group(0), w["conf"], "数字",
                                           pil_img, row_words, name_end_x)
            # I/l/O 易混修正：只对“看起来像数字”的词做（纯数字/I/l/O/小数点），
            # 否则 "Dot" 会被改成 "D0t" 读出假数字 0。
            if re.fullmatch(r"[0-9IlOo.,\-]+", w["text"]):
                cand = w["text"].replace(",", "").replace("I", "1").replace("l", "1") \
                    .replace("O", "0").replace("o", "0")
                m2 = NUM_RE.search(cand)
                if m2:
                    try:
                        val = float(m2.group(0))
                    except ValueError:
                        continue
                    rng = SLIDER_RANGES.get(item_id)
                    if rng and not (rng[0] - 1e-9 <= val <= rng[1] + 1e-9):
                        return None, 0.0, "滑杆值超出量程"
                    return _slider_cross_check(item_id, m2.group(0), w["conf"],
                                               "数字（I/l/O 易混修正）",
                                               pil_img, row_words, name_end_x)
        # 无数字 fallback：音频类滑条不显示数字，值只能从手柄位置估算
        if pil_img is not None:
            row_y = sum(w["y"] + w["h"] // 2 for w in row_words) / len(row_words)
            geo = find_slider_geometry(pil_img, row_y, name_end_x + 10,
                                       pil_img.size[0] - _sx(pil_img.size[0], 20))
            rng = SLIDER_RANGES.get(item_id)
            if geo is not None and rng is not None:
                tl, tr, hx = geo
                if tr > tl:
                    frac = (hx - tl) / (tr - tl)
                    est = rng[0] + frac * (rng[1] - rng[0])
                    dec = rng[2]
                    return str(round(est, dec)), 0.6, "手柄位置估算（无数字显示）"
        return None, 0.0, "滑杆行未读到数字"
    if kind == "toggle":
        # 开关行：左右两个按钮，选中者背景更亮。用像素亮度采样判定，不只靠文字。
        # OCR 常把 Off 读成小写 off（按钮暗、字淡），匹配必须不区分大小写。
        # 首选整段亮度法（按钮区对半比亮度）；退回词框中位数法。
        _TOGGLE_MAP = {"开": "开", "关": "关", "on": "开", "off": "关"}
        texts = [(w["text"], w) for w in right if w["text"].lower() in _TOGGLE_MAP]
        if pil_img is not None:
            row_y = int(sum(w["y"] + w["h"] // 2 for w in row_words) / len(row_words))
            side = _toggle_side_by_band(pil_img, row_y, name_end_x + 10, pil_img.size[0] - _sx(pil_img.size[0], 10))
            if side is not None:
                return ("开" if side[0] == "left" else "关"), 0.85, "整段亮度判定选中态"
        if pil_img is not None and len(texts) >= 1:
            import numpy as np
            arr = np.asarray(pil_img.convert("L"))
            scored = []
            for label, w in texts:
                cx = min(max(w["x"] + w["w"] // 2, 0), arr.shape[1] - 1)
                cy = min(max(w["y"] + w["h"] // 2, 0), arr.shape[0] - 1)
                y0, y1 = max(0, cy - _sy(arr.shape[0], 10)), min(arr.shape[0], cy + _sy(arr.shape[0], 11))
                x0, x1 = max(0, w["x"] - _sx(arr.shape[1], 4)), min(arr.shape[1], w["x"] + w["w"] + _sx(arr.shape[1], 5))
                bright = float(np.median(arr[y0:y1, x0:x1])) if y1 > y0 and x1 > x0 else 0.0
                scored.append((bright, _TOGGLE_MAP[label.lower()], w["conf"]))
            scored.sort(reverse=True)
            # 只读到一个词时不可全信（另一个按钮的词可能只是没读出来）：
            # 置信度压到 0.7，让第二遍双词亮度判定能覆盖它。
            conf = scored[0][2] if len(scored) >= 2 else min(scored[0][2], 0.7)
            return scored[0][1], conf, "亮度判定选中态（词框中位数）"
        if texts:
            return _TOGGLE_MAP[texts[0][0].lower()], min(texts[0][1]["conf"], 0.7), "仅文字（无亮度采样）"
        # OCR 连 On/Off 都没读出来时的几何兜底：值区左半/右半各取中位亮度，
        # 左边亮 = 开（游戏里开关行永远是左开右关），右边亮 = 关。
        if pil_img is not None and right:
            import numpy as np
            arr = np.asarray(pil_img.convert("L"))
            row_y = int(sum(w["y"] + w["h"] // 2 for w in row_words) / len(row_words))
            vx0 = name_end_x + 10
            vx1 = pil_img.size[0] - _sx(pil_img.size[0], 10)
            mid = (vx0 + vx1) // 2
            y0, y1 = max(0, row_y - _sy(arr.shape[0], 10)), min(arr.shape[0], row_y + _sy(arr.shape[0], 11))
            lb = float(np.median(arr[y0:y1, vx0:mid])) if mid > vx0 else 0.0
            rb = float(np.median(arr[y0:y1, mid:vx1])) if vx1 > mid else 0.0
            if abs(lb - rb) > 8:
                return ("开" if lb > rb else "关"), 0.6, "几何亮度兜底（OCR 未读到开关文字）"
        # 菱形复选框（音频页 -VOIP Ducks Music 等）：行右侧一个菱形框，
        # 勾选时框内有橙色对勾。扫值区的橙色像素（按 40px 列分段，某段 >=8 颗即勾选）。
        if pil_img is not None:
            import numpy as np
            rgb = np.asarray(pil_img.convert("RGB")).astype(int)
            row_y = int(sum(w["y"] + w["h"] // 2 for w in row_words) / len(row_words))
            y0, y1 = max(0, row_y - _sy(rgb.shape[0], 12)), min(rgb.shape[0], row_y + _sy(rgb.shape[0], 13))
            x0, x1 = name_end_x + 10, pil_img.size[0] - _sx(pil_img.size[0], 10)
            band = rgb[y0:y1, x0:x1]
            orange = (band[:, :, 0] > 170) & (band[:, :, 1] > 70) & (band[:, :, 1] < 210) & (band[:, :, 2] < 120)
            _step = _sx(orange.shape[1], 40)
            for sx in range(0, orange.shape[1], _step):
                if int(orange[:, sx:sx + _step].sum()) >= 8:
                    return "开", 0.65, "菱形复选框橙色对勾"
            return "关", 0.6, "菱形复选框无对勾"
        return None, 0.0, "开关行未读到 开/关"
    if kind == "choice":
        if not right:
            return None, 0.0, "下拉行未读到当前值"
        # 双按钮式选项行（旋转/固定、填充/信箱等）：两个选项并排，选中者背景更亮，
        # 必须用亮度判定，不能默认取左边的词。首选整段亮度法，退回词框中位数法。
        if pil_img is not None and len(right) >= 2:
            row_y = int(sum(w["y"] + w["h"] // 2 for w in row_words) / len(row_words))
            side = _toggle_side_by_band(pil_img, row_y, name_end_x + 10, pil_img.size[0] - _sx(pil_img.size[0], 10))
            if side is not None:
                v = right[0]["text"] if side[0] == "left" else right[1]["text"]
                opts = OPTIONS.get(item_id)
                if opts and v not in opts:
                    hit = _match_option(item_id, v)
                    if hit:
                        return hit, 0.85, "双按钮整段亮度判定+选项表匹配"
                    return v, 0.5, "双按钮整段亮度判定，值不在选项表: " + v
                return v, 0.85, "双按钮整段亮度判定选中态"
            import numpy as np
            arr = np.asarray(pil_img.convert("L"))
            scored = []
            for w in right:
                cx = min(max(w["x"] + w["w"] // 2, 0), arr.shape[1] - 1)
                cy = min(max(w["y"] + w["h"] // 2, 0), arr.shape[0] - 1)
                y0, y1 = max(0, cy - _sy(arr.shape[0], 10)), min(arr.shape[0], cy + _sy(arr.shape[0], 11))
                x0, x1 = max(0, w["x"] - _sx(arr.shape[1], 4)), min(arr.shape[1], w["x"] + w["w"] + _sx(arr.shape[1], 5))
                bright = float(np.median(arr[y0:y1, x0:x1])) if y1 > y0 and x1 > x0 else 0.0
                scored.append((bright, w))
            scored.sort(key=lambda t: t[0], reverse=True)
            if scored[0][0] - scored[1][0] > 10:
                v = scored[0][1]["text"]
                conf = scored[0][1]["conf"]
                opts = OPTIONS.get(item_id)
                if opts and v not in opts:
                    hit = _match_option(item_id, v)
                    if hit:
                        return hit, conf * 0.9, "双按钮亮度判定+选项表匹配"
                    return v, min(conf, 0.5), "双按钮亮度判定，值不在选项表: " + v
                return v, conf, "双按钮亮度判定选中态（中位数）"
            # 亮度差太小、无法判定时的几何兜底：左半亮取选项表第 1 项，右半亮取第 2 项。
            opts = OPTIONS.get(item_id)
            if opts and len(opts) >= 2:
                return opts[0] if scored[0][1] is right[0] else opts[1], 0.55, "双按钮几何兜底（亮度差过小）"
        v = right[0]["text"]
        opts = OPTIONS.get(item_id)
        if opts and v not in opts:
            # 允许 OCR 把个别字读错：与选项表做一次模糊比对（中文表，再试英文表）
            hit = _match_option(item_id, v)
            if hit:
                return hit, right[0]["conf"] * 0.9, "选项表模糊匹配"
            return v, min(right[0]["conf"], 0.5), "当前值不在选项表: " + v
        return v, right[0]["conf"], "下拉当前值"
    return None, 0.0, "未知类型 " + kind


def _match_option(item_id, v):
    """下拉值与选项表模糊匹配：先中文表（LCS >= 0.8），再英文表（LCS >= 0.8，
    如 OCR 把 Always 读成 Alwavs），返回中文选项值；都匹配不上返回 None。"""
    opts = OPTIONS.get(item_id)
    if opts:
        best = None
        for o in opts:
            r = _lcs_ratio(_norm_text(v), _norm_text(o))
            if r >= 0.8 and (best is None or r > best[1]):
                best = (o, r)
        if best:
            return best[0]
    en_opts = OPTIONS_EN.get(item_id)
    if en_opts and opts:
        best = None
        for idx, o in enumerate(en_opts):
            r = _lcs_ratio(_norm_text(v).lower(), _norm_text(o).lower())
            if r >= 0.8 and (best is None or r > best[1]):
                best = (idx, r)
        if best:
            return opts[best[0]]
    return None


def find_slider_geometry(pil_img, row_y, x0, x1):
    """视觉定位滑轨几何：找行内最亮的横向线段（滑轨）与手柄。
    返回 (track_left, track_right, handle_x) 或 None。用于拖动换算与无数字滑条估值。
    手柄检测：±12px 带内每列亮像素数（手柄是实心圆，亮像素远多于细轨线），
    5 列滑动平均后取峰——比“列均值 argmax”稳，不会被轨线噪声带偏。"""
    import numpy as np
    arr = np.asarray(pil_img.convert("L"))
    h, w = arr.shape
    y = int(min(max(row_y, 0), h - 1))
    band = arr[max(0, y - _sy(h, 12)):min(h, y + _sy(h, 13)), max(0, x0):min(w, x1)]
    if band.size == 0:
        return None
    col_max = band.max(axis=0)
    bright = col_max > 150
    runs = []
    s = None
    for i, b in enumerate(bright):
        if b and s is None:
            s = i
        elif not b and s is not None:
            runs.append((s, i - 1))
            s = None
    if s is not None:
        runs.append((s, len(bright) - 1))
    if not runs:
        return None
    # 最长的亮段 = 滑轨
    a, b = max(runs, key=lambda r: r[1] - r[0])
    if b - a < _sx(w, 40):
        return None
    track_left, track_right = max(0, x0) + a, max(0, x0) + b
    counts = (band[:, a:b + 1] > 150).sum(axis=0).astype(float)
    k = np.ones(5) / 5
    smooth = np.convolve(counts, k, mode="same")
    hx = int(a + int(np.argmax(smooth)))
    return track_left, track_right, max(0, x0) + hx


def value_to_x(value, lo, hi, track_left, track_right):
    """滑杆值 -> 滑轨上的 x 坐标（拖动目标点）。"""
    if hi <= lo:
        return track_left
    frac = (float(value) - lo) / (hi - lo)
    frac = min(1.0, max(0.0, frac))
    return int(track_left + frac * (track_right - track_left))

# ---------------- 游戏驱动（仅 Windows；Linux 下只跑离线识别） ----------------
class GameError(Exception):
    pass


class SettingsOpenError(GameError):
    pass


class GameNotRunningError(GameError):
    pass


class GameDriver:
    """Windows 侧：进程检测、窗口聚焦、截图、输入。"""
    GAME_PROCESSES = [
        "VALORANT-Win64-Shipping.exe",
        "VALORANT.exe",
        "RiotClientServices.exe",
    ]

    def __init__(self, on_log):
        self._log = on_log
        self._gui = None

    def _require_win(self):
        if sys.platform != "win32":
            raise GameError("仅 Windows 可操作游戏")

    def _import_gui(self):
        self._require_win()
        if self._gui is None:
            import pyautogui
            import mss
            from PIL import Image
            pyautogui.FAILSAFE = False
            pyautogui.PAUSE = 0
            # v4.1：PAUSE 归零。pyautogui 默认每次调用后停 0.1 秒；scroll() 里
            # moveTo + scroll 各停一次，等于每步白耗 0.2 秒以上。代码里已有明确的
            # sleep 管理等待，不需要 pyautogui 再插停顿。
            self._gui = (pyautogui, mss, Image)
        return self._gui

    def find_game_processes(self):
        self._require_win()
        import subprocess
        found = []
        try:
            out = subprocess.check_output(["tasklist"], text=True, errors="ignore",
                                          creationflags=_CREATE_NO_WINDOW)
            upper = out.upper()
            for p in self.GAME_PROCESSES:
                if p.upper() in upper:
                    found.append(p)
        except Exception as e:
            self._log(f"查进程出错: {e}")
        return found

    def game_pid(self):
        """游戏本体进程 PID（窗口聚焦要按 PID 匹配，v3.1 只按标题会抓错窗口）。"""
        self._require_win()
        import subprocess
        try:
            out = subprocess.check_output(
                ["tasklist", "/FI", "IMAGENAME eq VALORANT-Win64-Shipping.exe",
                 "/FO", "CSV", "/NH"], text=True, errors="ignore",
                creationflags=_CREATE_NO_WINDOW)
            for line in out.strip().splitlines():
                parts = [p.strip('"') for p in line.split('","')]
                if len(parts) >= 2 and parts[0].upper() == "VALORANT-WIN64-SHIPPING.EXE":
                    return int(parts[1])
        except Exception:
            pass
        return None

    def is_running(self):
        return bool(self.find_game_processes())

    def focus_game(self):
        """按 PID 找窗口并提到前面；找不到 PID 时退回标题匹配。"""
        self._require_win()
        import ctypes
        user32 = ctypes.windll.user32
        pid = self.game_pid()
        target = []

        def enum_cb(hwnd, _):
            try:
                if not user32.IsWindowVisible(hwnd):
                    return True
                length = user32.GetWindowTextLengthW(hwnd)
                if length == 0:
                    return True
                buf = ctypes.create_unicode_buffer(length + 1)
                user32.GetWindowTextW(hwnd, buf, length + 1)
                title = buf.value
                if "VALORANT" in title or "无畏契约" in title:
                    if pid is None:
                        target.append(hwnd)
                    else:
                        wpid = ctypes.c_ulong(0)
                        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(wpid))
                        if wpid.value == pid:
                            target.append(hwnd)
            except Exception:
                pass
            return True

        cb = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(enum_cb)
        user32.EnumWindows(cb, 0)
        if not target:
            return False
        hwnd = target[0]
        user32.ShowWindow(hwnd, 9)
        user32.SetForegroundWindow(hwnd)
        time.sleep(0.8)
        return True

    def install_path(self):
        """注册表读安装路径；读不到才用固定盘符兜底。"""
        self._require_win()
        try:
            import winreg
            for key_path in (r"SOFTWARE\WOW6432Node\Riot Games\VALORANT",
                             r"SOFTWARE\Riot Games\VALORANT"):
                try:
                    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as k:
                        for val_name in ("ProductPath", "Path", "InstallPath"):
                            try:
                                v, _ = winreg.QueryValueEx(k, val_name)
                                if v and os.path.isdir(str(v)):
                                    return str(v)
                            except OSError:
                                pass
                except OSError:
                    pass
        except Exception:
            pass
        for drive in ("C", "D", "E"):
            p = f"{drive}:\\Riot Games\\VALORANT\\live"
            if os.path.isdir(p):
                return p
        return None

    def screenshot(self):
        pyautogui, mss, Image = self._import_gui()
        with mss.mss() as sct:
            shot = sct.grab(sct.monitors[1])
            return Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

    def size(self):
        pyautogui, _, _ = self._import_gui()
        return pyautogui.size()

    def scroll(self, amount, x=None, y=None):
        pyautogui, _, _ = self._import_gui()
        w, h = pyautogui.size()
        # v4.6：滚轮默认停屏幕中央（0.5w, 0.5h），回到 v4.2 的做法。
        # v4.4 曾改停左侧行名区（0.30w），用户反馈光标跑左边去了；v4.3 的滚动条轨道
        # （0.965w）则根本不翻页。中央在列表面板内、可滚动，v4.2 实测无误触问题。
        # 显式传 x/y 的调用不受影响。
        pyautogui.moveTo(x if x is not None else w // 2,
                         y if y is not None else h // 2)
        pyautogui.scroll(amount)

    def scroll_page(self, direction=-1, overlap_rows=3):
        """滚大约一屏：刻度数 = 屏高 ÷ 行高 − 重叠行。
        行高按 1080p 下 ROW_H=34px 随屏高缩放，故一屏的刻度数与分辨率无关
        （1080/34 ≈ 31 刻度，减 3 行重叠后约 28 刻度/步）。
        相邻截图重叠 overlap_rows 行（> 1 行高），不漏行；direction -1 往下、+1 往上。
        v4.1：原来每步只 scroll(-5)（约 5 行，不到一屏的四分之一），
        翻一页要十几步、每步还被 pyautogui PAUSE 拖 0.2 秒，识别翻页极慢。
        v4.3：重叠行 5 -> 3（仍大于 1 行高，不漏行；每步约 28 刻度，比原来 26
        刻度翻得更远，总步数更少）。"""
        pyautogui, _, _ = self._import_gui()
        _, h = pyautogui.size()
        row_h = ROW_H * h / 1080.0
        clicks = max(3, int(h / row_h) - overlap_rows)
        self.scroll(direction * clicks)

    def click(self, x, y, button="left"):
        pyautogui, _, _ = self._import_gui()
        pyautogui.click(x, y, button=button)

    def click_xbutton(self, x, y, which="x1"):
        """点鼠标侧键（XBUTTON1/XBUTTON2）。pyautogui 只认 left/middle/right，
        传 "x1"/"x2" 会直接抛 ValueError（v4.3 真机 bug：套用遇到侧键绑定就卡死，
        异常杀死引擎线程、界面停在半途）。改走 Win32 mouse_event 直发。"""
        pyautogui, _, _ = self._import_gui()
        pyautogui.moveTo(x, y)
        import ctypes
        user32 = ctypes.windll.user32
        data = 0x0001 if which == "x1" else 0x0002
        user32.mouse_event(0x0080, 0, 0, data, 0)  # MOUSEEVENTF_XDOWN
        time.sleep(0.05)
        user32.mouse_event(0x0100, 0, 0, data, 0)  # MOUSEEVENTF_XUP

    def drag(self, x1, y1, x2, y2, duration=0.4):
        pyautogui, _, _ = self._import_gui()
        pyautogui.moveTo(x1, y1)
        pyautogui.mouseDown()
        pyautogui.moveTo(x2, y2, duration=duration)
        pyautogui.mouseUp()

    def press(self, key):
        pyautogui, _, _ = self._import_gui()
        pyautogui.press(key)

    def hotkey(self, *keys):
        pyautogui, _, _ = self._import_gui()
        pyautogui.hotkey(*keys)

    def type_text(self, text):
        pyautogui, _, _ = self._import_gui()
        pyautogui.typewrite(text, interval=0.04)


def screen_hash(pil_img):
    """64x36 灰度缩略图的 md5：翻页到底判定用（滚后哈希不变 = 已到底）。"""
    return hashlib.md5(screen_thumb(pil_img)).hexdigest()


def screen_thumb(pil_img):
    """64x36 灰度缩略图的原始字节：到底判定用（v4.3，容差比对需要字节本身）。
    v4.8：只取设置列表面板内部（x 0.12–0.88，y 0.20–0.90）再缩略——
    整屏缩略图会把面板外动态游戏大厅背景也算进去，背景动画一变，
    到底时两帧也对不上，翻页空转到 100 屏上限才停（用户反馈：翻到底
    就不动、过好一会才动）；面板内部是静态 UI，到底时三帧即判停。
    三处到底判定（识别翻页、套用第一遍、套用第二遍）都走这里，一并修好。"""
    w, h = pil_img.size
    panel = pil_img.crop((int(w * 0.12), int(h * 0.20),
                          int(w * 0.88), int(h * 0.90)))
    return panel.convert("L").resize((64, 36)).tobytes()


def thumbs_similar(a, b, diff_thresh=8, max_frac=0.02):
    """两张 64x36 灰度缩略图是否近似相同（v4.3，动态背景容差）。
    精确相等直接判相同；否则逐像素比：绝对差 > diff_thresh
    的像素占比 < max_frac 即判相同。设置界面背后是动态游戏大厅画面，
    缩略图里总有像素在变，精确 md5 永远对不上、翻页会跑满 100 屏；
    动态背景只是小范围低幅变化，真翻页一屏内容几乎全变（占比远超 0.02），
    不会误判到底。"""
    if a == b:
        return True
    n = len(a)
    if len(b) != n or n == 0:
        return False
    diff = sum(1 for x, y in zip(a, b) if abs(x - y) > diff_thresh)
    return diff / n < max_frac


OCR_CHUNK = 8  # v4.3：recognize_images 分块 OCR 的每批张数（批间检查停止）


# ---------------- 识别与应用引擎 ----------------
class AIEngine:
    def __init__(self, store, on_log, on_status, ocr_workers=4, full_dropdowns=False):
        self.store = store
        self.on_log = on_log
        self.on_status = on_status
        self.full_dropdowns = full_dropdowns
        self._stop = False
        self._ocr = OCRPool(workers=ocr_workers)
        self.driver = GameDriver(self._log)
        self.timer = Timer()
        self.last_report = {}

    def _log(self, msg):
        line = log(msg)
        if self.on_log:
            self.on_log(line)

    def _status(self, msg):
        if self.on_status:
            self.on_status(msg)

    def stop(self):
        self._stop = True

    def _poll_stop_key(self):
        """轮询 F9 停止键（v4.2）。Windows 用 ctypes GetAsyncKeyState(0x78) 轮询，
        不装全局键盘钩子（keyboard/pynput 的钩子有 Vanguard 风险），只读按键状态。
        高位=当前正按下，低位=上次轮询后按过一次（点按一下也不会漏）。
        Linux 下 ctypes.windll 不存在，走 except 返回 False。按到就设 _stop 并返回 True。"""
        if self._stop:
            return True
        try:
            import ctypes
            if ctypes.windll.user32.GetAsyncKeyState(0x78) & 0x8001:
                self._stop = True
                self._log("已按 F9 停止。")
                return True
        except Exception:
            pass
        return False

    def _prime_stop_key(self):
        """清掉 F9 的“上次轮询后按过”低位，避免开跑瞬间误触上一次的按键残留。
        在 recognize_all / apply_all 开头调一次（只清位，不设 _stop）。"""
        try:
            import ctypes
            ctypes.windll.user32.GetAsyncKeyState(0x78)
        except Exception:
            pass

    # ---------- 读一屏（纯函数：给图 + 目标 id 列表，返回识别结果） ----------
    def read_screen_image(self, pil_img, want_ids):
        """返回 (found, unmatched_rows)。
        found: {id: {"value": str, "conf": float, "x": int, "y": int, "detail": str}}
        unmatched_rows: [行文本]（OCR 读到但不在清单里的行，供人工复核，绝不静默错认）。
        三档识别：整屏 -> 2 倍放大重跑（漏项+弱项）-> 值区 3 倍放大重读（单字值/估算值）。
        末尾还有位置回退：夹在两个已识别项之间的未匹配行，若值能解析则按顺序认领。"""
        import numpy as np
        from PIL import Image
        img = pil_img
        words = [w for w in self._ocr.ocr_image(np.array(img)) if w["conf"] >= 0.35]
        found, rows, needs_zoom = self._match_words(img, words, want_ids)
        # 第二档：对没匹配上的行做放大+增强重跑；同时重跑低置信度/估算值/空键位
        missing = [i for i in want_ids if i not in found]
        weak = [i for i, f in found.items()
                if f["conf"] < 0.8 or "估算" in f.get("detail", "") or "兜底" in f.get("detail", "")
                or (BY_ID.get(i, (None,) * 7)[6] == "key" and f.get("value") == "")]
        if missing or weak:
            big = enhance_image(img)
            arr2 = np.array(big)
            words2 = [w for w in self._ocr.ocr_image(arr2) if w["conf"] >= 0.35]
            # 坐标除以 2 换回原图
            for w in words2:
                w["x"] //= 2; w["y"] //= 2; w["w"] //= 2; w["h"] //= 2
            found2, rows2, zoom2 = self._match_words(
                img, words2, missing + weak,
                claimed={f["y"]: i for i, f in found.items()})
            for k, v in found2.items():
                if k in found and "手柄位置校验" in found[k].get("detail", ""):
                    # v4.5：手柄校验过的滑条值，只采纳与手柄估算一致的重读数；
                    # 否则是同一批错数字换了个置信度，保留手柄估算。
                    try:
                        if abs(float(v["value"]) - float(found[k]["value"])) > _slider_geo_tol(k):
                            continue
                    except (TypeError, ValueError):
                        continue
                if k not in found or v["conf"] > found[k]["conf"]:
                    found[k] = v
            needs_zoom.update(zoom2)
            rows = rows2 if len(rows2) > len(rows) else rows
        # 第三档：值区放大重读——单字值（1、A、D）整屏 OCR 常漏；
        # 把该行的值区裁出来 3 倍放大再读。
        for item_id, (row_words, name_end_x) in list(needs_zoom.items()):
            if item_id in found:
                f0 = found[item_id]
                # v4.7：滑条不跳过放大核对——整屏读数再自信也可能是错数字，
                # 必须用放大重读验一遍。
                if f0["conf"] >= 0.9 and "估算" not in f0.get("detail", "") \
                        and "兜底" not in f0.get("detail", "") and f0.get("value") != "" \
                        and BY_ID[item_id][6] != "slider":
                    continue
            y0 = max(0, min(w["y"] for w in row_words) - _sy(img.size[1], 8))
            y1 = min(img.size[1], max(w["y"] + w["h"] for w in row_words) + _sy(img.size[1], 8))
            x0 = max(0, name_end_x)
            x1 = img.size[0]
            if y1 <= y0 or x1 <= x0:
                continue
            crop = img.crop((x0, y0, x1, y1))
            big = crop.resize((crop.size[0] * 3, crop.size[1] * 3), Image.LANCZOS)
            zwords = [w for w in self._ocr.ocr_image(np.array(big)) if w["conf"] >= 0.3]
            if not zwords:
                continue
            for w in zwords:
                w["x"] = w["x"] // 3 + x0; w["y"] = w["y"] // 3 + y0
                w["w"] //= 3; w["h"] //= 3
            # v4.7：值区词只取放大重读的结果——原行里的旧值词（如错读的 7.00）
            # 若留在行里，解析会先撞上它，放大读对了也白读；名字词仍取原行。
            zrow = sorted([w for w in row_words if w["x"] <= name_end_x + 10] + zwords,
                          key=lambda w: w["x"])
            val, conf, detail = parse_row_value(item_id, BY_ID[item_id][6], zrow, name_end_x, img)
            if val is None:
                continue
            replace = (item_id not in found or conf > found[item_id]["conf"]
                       or "估算" in found[item_id].get("detail", "")
                       or "兜底" in found[item_id].get("detail", "")
                       or found[item_id].get("value") == ""
                       or BY_ID[item_id][6] == "slider")
            if replace and "手柄位置校验" in found.get(item_id, {}).get("detail", ""):
                # v4.5：手柄校验过的滑条值，放大重读只有与手柄估算一致才采纳，
                # 否则保留手柄估算（放大也可能读出同一批错数字）。
                try:
                    replace = abs(float(val) - float(found[item_id]["value"])) <= _slider_geo_tol(item_id)
                except (TypeError, ValueError):
                    replace = False
            if replace:
                cy = sum(w["y"] + w["h"] // 2 for w in row_words) / len(row_words)
                right = [w for w in zrow if w["x"] > name_end_x + 10]
                if right:
                    vw = right[0]
                    vx, vy = vw["x"] + vw["w"] // 2, vw["y"] + vw["h"] // 2
                else:
                    vx, vy = int(name_end_x + _sx(img.size[0], 60)), int(cy)
                # v4.2 双槽位：放大重读也要补副格中心，否则主流程的 vx2 会被重读覆盖掉。
                vx2, vy2 = None, vy
                if BY_ID[item_id][6] == "key":
                    _, sub_ws = _split_dual_key(right, img.size[0])
                    if sub_ws:
                        vx2 = (sub_ws[0]["x"] + sub_ws[-1]["x"] + sub_ws[-1]["w"]) // 2
                    else:
                        # 估算值钳制在副格内（<=0.68w），防未绑定行的 vx 偏右时点出面板
                        vx2 = min(vx + int(img.size[0] * 0.165), int(img.size[0] * 0.68))
                found[item_id] = {"value": val, "conf": float(conf),
                                  "x": int(name_end_x + _sx(img.size[0], 60)), "y": int(cy),
                                  "vx": vx, "vy": vy, "vx2": vx2, "vy2": vy2,
                                  "detail": detail + "（值区放大重读）"}
        # 位置回退：仍未找到的项，若其在清单顺序里的前后邻居都已找到，
        # 且两邻居纵向之间恰有一行未匹配行、其值能按该项类型解析，则认领该行。
        still_missing = [i for i in want_ids if i not in found]
        if still_missing:
            row_lines = []
            for row in rows:
                line = "".join(w["text"] for w in row)
                cy = sum(w["y"] + w["h"] // 2 for w in row) / len(row)
                row_lines.append((line, cy, row))
            order = {i: idx for idx, i in enumerate(want_ids)}
            for item_id in still_missing:
                idx = order.get(item_id)
                if idx is None:
                    continue
                # 邻居取清单顺序里前后最近的“已找到”项（不只 idx±1：
                # 相邻项可能属于别的子标签页、在本图里根本不存在）。
                prev_id = None
                for j in range(idx - 1, -1, -1):
                    if want_ids[j] in found:
                        prev_id = want_ids[j]
                        break
                next_id = None
                for j in range(idx + 1, len(want_ids)):
                    if want_ids[j] in found:
                        next_id = want_ids[j]
                        break
                if not prev_id or not next_id:
                    continue
                y_lo, y_hi = found[prev_id]["y"], found[next_id]["y"]
                if y_lo > y_hi:
                    y_lo, y_hi = y_hi, y_lo
                cands = [(ln, cy, rw) for (ln, cy, rw) in row_lines
                         if y_lo < cy < y_hi and match_name(ln, [BY_ID[item_id]]) is None
                         and match_name(ln) is None]
                if len(cands) != 1:
                    continue
                ln, cy, rw = cands[0]
                d = BY_ID[item_id]
                # 名字结束 x：取该行最左词的右端（名字词通常是行内最左的词）
                name_end_x = rw[0]["x"] + rw[0]["w"]
                val, conf, detail = parse_row_value(item_id, d[6], rw, name_end_x, img)
                if val is None:
                    continue
                right = [w for w in rw if w["x"] > name_end_x + 10]
                if right:
                    vw = right[0]
                    vx, vy = vw["x"] + vw["w"] // 2, vw["y"] + vw["h"] // 2
                else:
                    vx, vy = int(name_end_x + _sx(img.size[0], 60)), int(cy)
                found[item_id] = {"value": val, "conf": 0.5,
                                  "x": int(name_end_x + _sx(img.size[0], 60)), "y": int(cy),
                                  "vx": vx, "vy": vy, "detail": "位置回退：" + detail}
        # 未识别行：所有含中文的行文本里，没被任何已识别项占用的
        unmatched = []
        for row in cluster_rows(words, img.size[1]):
            line = "".join(w["text"] for w in row)
            if not line.strip() or len(_norm_text(line)) < 2:
                continue
            if match_name(line) is None and not any(
                    kw in line for kw in ("设置", "关闭", "重置", "应用", "还原")):
                unmatched.append(line)
        return found, unmatched


    def _match_words(self, pil_img, words, want_ids, claimed=None):
        """行 -> 设置项匹配 + 值解析。返回 (found, rows, needs_zoom)。
        needs_zoom: {item_id: (row_words, name_end_x)}——值没读到/是估算/是空键位的行，
        供读屏流程做值区放大重读。
        claimed: {行中心 y: item_id}——上一遍已认领的行；本遍若某行已被别的项认领
        （中心 y 相差 <=15），就不许再把它判给另一项（防第二遍把 G23 的行
        重判给 G24，或把同名异页的行判错页）。"""
        rows = cluster_rows(words, pil_img.size[1])
        want_defs = [BY_ID[i] for i in want_ids]
        found = {}
        needs_zoom = {}
        for row in rows:
            line = "".join(w["text"] for w in row)
            m = match_name(line, want_defs)
            if not m:
                continue
            item_id, level, score = m
            if item_id in found:
                # 同名多项（如主要页内线/外线各一个“允许垂直缩放”）：取尚未认领的同名项。
                # 只认同名候选，不放宽到别的项，避免把重叠屏的重复行错判给相似项。v4.1 新增。
                same = [d for d in want_defs
                        if _norm_text(d[4]) == _norm_text(BY_ID[item_id][4])
                        and d[0] not in found]
                if not same:
                    continue
                item_id, level, score = same[0][0], 1, 1.0
            if claimed:
                cy0 = sum(w["y"] + w["h"] // 2 for w in row) / len(row)
                for cy_c, owner in claimed.items():
                    if abs(cy0 - cy_c) <= _sy(pil_img.size[1], 15) and owner != item_id:
                        m = None
                        break
                if m is None:
                    continue
            d = BY_ID[item_id]
            # 名字在行内的结束 x：按名字长度从左累加词宽（名字在左、值在右）。
            # 模糊匹配时用 LCS（按较长者归一）从左累加，直到比值跌破 0.65 为止。
            line_norm = _norm_text(line)
            name_norm = _norm_text(d[4])
            en_norm = _norm_text(d[5])
            need = 0
            if en_norm and line_norm.lower().startswith(en_norm.lower()):
                need = len(en_norm)
            elif name_norm and name_norm in line_norm:
                need = len(name_norm)
            name_end_x = 0
            if need:
                acc = 0
                for w in row:
                    acc += len(_norm_text(w["text"]))
                    name_end_x = max(name_end_x, w["x"] + w["w"])
                    if acc >= need:
                        break
            else:
                acc_txt = ""
                for w in row:
                    cand = acc_txt + _norm_text(w["text"])
                    r = 0.0
                    for nm in (name_norm, en_norm):
                        if not nm:
                            continue
                        lcs = _lcs_len(cand.lower(), nm.lower())
                        r = max(r, lcs / max(len(cand), len(nm)))
                    # 阈值 0.75：0.65 时“名字+值”也会被 whole 吃掉
                    #（如 ShowMaoReaionNames+Alwavs 与 ShowMapRegionNames 的比是 0.667，
                    # 曾导致名字结束 x 落到行尾、值区为空、整行漏识别）。
                    if r >= 0.75 or acc_txt == "":
                        acc_txt = cand
                        name_end_x = max(name_end_x, w["x"] + w["w"])
                    else:
                        break
            if name_end_x == 0:
                name_end_x = row[0]["x"] + row[0]["w"]
            val, conf, detail = parse_row_value(item_id, d[6], row, name_end_x, pil_img)
            if val is None:
                needs_zoom[item_id] = (row, name_end_x)
                continue
            if "手柄位置校验" in detail:
                # v4.5：手柄校验过的滑条值也进放大重读——3 倍放大常能读对数字，
                # 读对了就用精确数字（需与手柄估算一致才采纳，见 read_screen_image）。
                needs_zoom[item_id] = (row, name_end_x)
            elif d[6] == "slider" and detail.startswith("数字"):
                # v4.7：有数字的滑条一律放大核对——整屏 OCR 读小数字常错位
                # （如 1.00→7.00），且错得自信时不会触发任何重读；值区裁出来
                # 放大 3 倍直接读字才是正路，手柄位置只当裁判。
                needs_zoom[item_id] = (row, name_end_x)
            cy = sum(w["y"] + w["h"] // 2 for w in row) / len(row)
            # 值格中心（应用时点这里）：取名字右侧第一个词的中心
            right = [w for w in row if w["x"] > name_end_x + 10]
            if right:
                vw = right[0]
                vx, vy = vw["x"] + vw["w"] // 2, vw["y"] + vw["h"] // 2
            else:
                vx, vy = int(name_end_x + _sx(pil_img.size[0], 60)), int(cy)
            # v4.2 双槽位：副格中心（套用副绑定时点这里）。有副格词就取副格词中心；
            # 没有（副格为空/未读到）就按实拍格心距 0.165w 估算，vy 与主格同行。
            # 估算值钳制在副格内（<=0.68w），防未绑定行的 vx 偏右时点出面板。
            vx2, vy2 = None, vy
            if d[6] == "key":
                _, sub_ws = _split_dual_key(right, pil_img.size[0])
                if sub_ws:
                    vx2 = (sub_ws[0]["x"] + sub_ws[-1]["x"] + sub_ws[-1]["w"]) // 2
                else:
                    vx2 = min(vx + int(pil_img.size[0] * 0.165), int(pil_img.size[0] * 0.68))
            found[item_id] = {"value": val, "conf": float(conf),
                              "x": int(name_end_x + _sx(pil_img.size[0], 60)), "y": int(cy),
                              "vx": vx, "vy": vy, "vx2": vx2, "vy2": vy2,
                              "detail": detail}
            # 估算值、空键位、兜底值都要进放大重读：放大常能读到真数字/真键
            if ("估算" in detail or "兜底" in detail
                    or (d[6] == "key" and val == "")):
                needs_zoom[item_id] = (row, name_end_x)
        return found, rows, needs_zoom


    def recognize_image_file(self, path):
        from PIL import Image
        img = Image.open(path).convert("RGB")
        found, unmatched = self.read_screen_image(img, RECOGNIZABLE_IDS)
        return {"file": os.path.basename(path), "found": found, "unmatched": unmatched,
                "size": img.size}

    # ---------- 游戏检测与设置界面 ----------
    def ensure_game_running(self, ask_launch=None):
        """进程在就直接用；不在时问用户要不要启动（ask_launch 回调返回 True/False），
        绝不静默自动启动。返回 True=游戏已在运行且已聚焦。"""
        if self.driver.is_running():
            self._log("检测到游戏进程，直接继续。")
            self.driver.focus_game()
            return True
        self._log("未检测到游戏进程。")
        if ask_launch is None or not ask_launch():
            raise GameNotRunningError("游戏未运行（用户选择不启动）。请先打开无畏契约。")
        path = self.driver.install_path()
        exe = os.path.join(path, "VALORANT.exe") if path else None
        if not exe or not os.path.exists(exe):
            exe = os.path.join(path, "RiotClientServices.exe") if path else None
        if not exe or not os.path.exists(exe):
            raise GameNotRunningError("没找到游戏安装位置，请手动打开一次游戏。")
        self._log(f"正在启动游戏：{exe}")
        import subprocess
        subprocess.Popen([exe], shell=False, creationflags=_CREATE_NO_WINDOW)
        for _ in range(30):
            time.sleep(5)
            if self.driver.is_running():
                time.sleep(3)
                self.driver.focus_game()
                return True
        raise GameNotRunningError("等了很久游戏还没起来，请手动打开游戏后再试。")

    def _settings_tabs_visible(self, img):
        import numpy as np
        words = self._ocr.ocr_image(np.array(img))
        text = "".join(w["text"] for w in words)
        tabs = ["通用", "控制", "准星", "画面", "音频", "观战"]
        return sum(1 for t in tabs if t in text)

    def open_settings(self):
        """打开设置并验证确实打开了。验证失败报“请手动打开设置界面”，绝不报“打开游戏”。
        v4.2 稳健流程（真机反馈：用户不先开设置就打不开）：Esc 菜单 → 点“设置”文字 →
        点主菜单右上角齿轮 → 整轮重试一遍；每一步都以“看到 ≥2 个设置标签”为准，
        不许凭感觉认成功。齿轮点错面板时按 Esc 关掉再试。"""
        for attempt in range(2):
            img = self.driver.screenshot()
            if self._settings_tabs_visible(img) >= 2:
                return True
            self.driver.focus_game()
            self.driver.press("esc")
            time.sleep(1.5)
            img = self.driver.screenshot()
            if self._settings_tabs_visible(img) >= 2:
                return True
            # 对局中 Esc 菜单：点“设置”文字。菜单动画慢时再等一次重找。
            if self._click_text_on(img, "设置"):
                time.sleep(1.2)
                img = self.driver.screenshot()
                if self._settings_tabs_visible(img) >= 2:
                    self._log("已打开设置。")
                    return True
            else:
                time.sleep(0.8)
                img = self.driver.screenshot()
                if self._click_text_on(img, "设置"):
                    time.sleep(1.2)
                    img = self.driver.screenshot()
                    if self._settings_tabs_visible(img) >= 2:
                        self._log("已打开设置。")
                        return True
            # 主菜单：设置是右上角齿轮图标、没有“设置”文字，OCR 找不到。
            # 按相对坐标点齿轮（约 0.965w、0.05h）；点错面板时 Esc 关掉。
            w, h = img.size
            self.driver.click(int(w * 0.965), int(h * 0.05))
            time.sleep(1.2)
            img = self.driver.screenshot()
            if self._settings_tabs_visible(img) >= 2:
                self._log("已打开设置（主菜单齿轮）。")
                return True
            self.driver.press("esc")
            time.sleep(0.5)
            self._log(f"打开设置第 {attempt + 1} 轮未成功，重试。")
        raise SettingsOpenError(
            "未能打开设置界面。请手动打开（主菜单右上角齿轮 / 对局中按 Esc → 设置），然后点重试。")

    def close_settings(self):
        try:
            img = self.driver.screenshot()
            if self._click_text_on(img, "关闭设置"):
                self._log("已关闭设置。")
                return True
        except Exception:
            pass
        try:
            self.driver.press("esc")
        except Exception:
            pass
        return False

    def _click_text_on(self, img, text):
        import numpy as np
        for w in self._ocr.ocr_image(np.array(img)):
            if w["text"] == text or _norm_text(w["text"]) == _norm_text(text):
                self.driver.click(w["x"] + w["w"] // 2, w["y"] + w["h"] // 2)
                time.sleep(0.8)
                return True
        return False

    def goto_tab(self, main_tab, sub_tab=""):
        img = self.driver.screenshot()
        names = [main_tab] + ALIASES.get(main_tab, [])
        ok = False
        for n in names:
            if self._click_text_on(img, n):
                ok = True
                break
        if not ok:
            return False
        time.sleep(0.8)
        if sub_tab:
            img = self.driver.screenshot()
            for n in [sub_tab] + ALIASES.get(sub_tab, []):
                if self._click_text_on(img, n):
                    time.sleep(0.8)
                    return True
            return False
        return True

    # ---------- 系统翻页：先连拍截图到底，再并行 OCR ----------
    def capture_all_screens(self):
        """一屏一屏往下翻，每屏截图；滚后画面无变化 = 已到底，立即停。
        每屏等 0.05 秒让内容稳定（v4.3：0.1 -> 0.05，翻页再提速）。返回截图列表（不含重复的底屏）。
        v4.1：每步滚一屏（scroll_page，约 26 刻度，留 5 行重叠不漏行）。
        v4.2：步数上限 20 -> 100（v4.1 砍到 20 后真机翻不到底，键位页翻一半就停；
        100 只作防死循环的安全阀，正常靠哈希到底停）。触顶未到底时记醒目日志。
        v4.3：到底判定改容差相似度（thumbs_similar）+ 无进展计数——设置界面背后是
        动态游戏大厅画面，精确 md5 永远对不上，旧判定会跑满 100 屏；连续 3 屏画面
        无变化即判到底，无变化的屏不追加（不留重复底屏）。"""
        self.driver.scroll_page(+1)
        time.sleep(0.05)
        self.driver.scroll_page(+1)
        time.sleep(0.05)
        shots = []
        prev_thumb = None
        no_progress = 0
        hit_cap = True
        for i in range(100):
            if self._stop or self._poll_stop_key():
                break
            img = self.driver.screenshot()
            thumb = screen_thumb(img)
            if prev_thumb is not None and thumbs_similar(prev_thumb, thumb):
                no_progress += 1
                if no_progress >= 3:
                    self._log(f"连续 3 屏画面无变化，已翻到底，共 {len(shots)} 屏。")
                    self._status("已翻到底，正在识别…")
                    hit_cap = False
                    break
                # 画面无变化：不追加重复底屏，再滚一次（可能只是动画帧/动态背景巧合）
                self.driver.scroll_page(-1)
                time.sleep(0.05)
                continue
            no_progress = 0
            shots.append(img)
            prev_thumb = thumb
            self._status(f"正在翻页：第 {len(shots)} 屏…")
            self.driver.scroll_page(-1)
            time.sleep(0.05)
        if hit_cap and not self._stop and len(shots) >= 100:
            self._log("警告：翻页已达上限 100 屏但未检测到底部，可能漏行。")
        return shots

    def recognize_images(self, images, want_ids):
        """批量识别一组截图（并行 OCR + 放大二档补扫）。返回 (found, unmatched)。
        v4.3：分块 OCR，每 8 张一批，批与批之间检查停止——旧版把全部截图一次性
        交给 ocr_batch（100 张要几分钟），这段时间按 F9/点停止毫无反应。
        停了就立即返回已识别的部分结果；“全部找齐提前结束”的逻辑保留。"""
        import numpy as np
        found = {}
        unmatched = []
        remaining = list(want_ids)
        self._last_words = []  # 供 ADS 镜像区复用，不重复 OCR；分块累积，只含已 OCR 的图
        for start in range(0, len(images), OCR_CHUNK):
            if self._stop or self._poll_stop_key():
                break
            batch = images[start:start + OCR_CHUNK]
            arrays = [np.array(im) for im in batch]
            self.timer.start("OCR")
            all_words = self._ocr.ocr_batch(arrays)
            self.timer.stop()
            self._last_words.extend(zip(batch, all_words))
            for img, words in zip(batch, all_words):
                words = [w for w in words if w["conf"] >= 0.35]
                # v4.2 根因修复：_match_words 返回 3 元组 (found, rows, needs_zoom)，
                # v4.1 这里按 2 个解包，ValueError 被上层吞掉导致在线识别静默死亡
                # （用户看到的就是“翻到 20 屏就不动了”）。rows/needs_zoom 本函数不用。
                f, _, _ = self._match_words(img, words, remaining)
                found.update(f)
                remaining = [i for i in remaining if i not in found]
                for row in cluster_rows(words, img.size[1]):
                    line = "".join(w["text"] for w in row)
                    if line.strip() and len(_norm_text(line)) >= 2 and match_name(line) is None:
                        if not any(k in line for k in ("设置", "关闭", "重置", "应用", "还原")):
                            unmatched.append(line)
                if not remaining:
                    break
            if not remaining:
                break
        # 第二档：放大重跑仍缺的项（同样分块 + 逐批检查停止）
        if remaining:
            for start in range(0, len(images), OCR_CHUNK):
                if self._stop or self._poll_stop_key():
                    break
                batch = images[start:start + OCR_CHUNK]
                big_arrays = [np.array(enhance_image(im)) for im in batch]
                self.timer.start("OCR-放大")
                words2_all = self._ocr.ocr_batch(big_arrays)
                self.timer.stop()
                for img, words2 in zip(batch, words2_all):
                    for w in words2:
                        w["x"] //= 2; w["y"] //= 2; w["w"] //= 2; w["h"] //= 2
                    words2 = [w for w in words2 if w["conf"] >= 0.35]
                    f, _, _ = self._match_words(img, words2, remaining)
                    found.update(f)
                    remaining = [i for i in remaining if i not in found]
                    if not remaining:
                        break
                if not remaining:
                    break
        return found, unmatched

    # ---------- 特工档案 ----------
    def read_agent_profile_name(self):
        """读控制页顶部的档案选择器当前值；找不到就按默认档案处理。"""
        try:
            img = self.driver.screenshot()
            import numpy as np
            top = img.crop((0, 0, img.size[0], max(140, img.size[1] // 6)))
            words = self._ocr.ocr_image(np.array(top))
            text = "".join(w["text"] for w in words)
            for name in self.store.profile_names():
                if name and name in text:
                    return name
            if "默认" in text:
                return DEFAULT_PROFILE_NAME
        except Exception as e:
            self._log(f"读档案名失败，按默认档案处理：{e}")
        return DEFAULT_PROFILE_NAME

    def select_agent_profile(self, name):
        """在游戏内切到指定档案；切不到返回 False（绝不跨档案套用）。"""
        if name == self.read_agent_profile_name():
            return True
        try:
            img = self.driver.screenshot()
            import numpy as np
            top = img.crop((0, 0, img.size[0], max(140, img.size[1] // 6)))
            words = self._ocr.ocr_image(np.array(top))
            cur = None
            for w in words:
                if w["text"] in self.store.profile_names() or w["text"] == "默认":
                    cur = w
                    break
            if not cur:
                self._log("未找到档案选择器，无法切换档案。")
                return False
            self.driver.click(cur["x"] + cur["w"] // 2, cur["y"] + cur["h"] // 2)
            time.sleep(0.8)
            img = self.driver.screenshot()
            if self._click_text_on(img, name):
                time.sleep(0.8)
                return self.read_agent_profile_name() == name
        except Exception as e:
            self._log(f"切换档案出错：{e}")
        return False

    # ---------- 识别：遍历全部标签，系统翻页到底 ----------
    def recognize_all(self, ask_launch=None):
        """返回报告 dict。完整模式（full_dropdowns=True）下还会点开每个下拉枚举选项。"""
        self.timer = Timer()
        self.timer.start("识别总计")
        # v4.2：新一轮开始前清掉上一轮的停止标志（F9 停过一次后，下次识别要能正常跑），
        # 并清掉 F9 按键残留位，避免开跑瞬间误触。
        self._stop = False
        self._prime_stop_key()
        self._log("开始识别当前设置。按 F9 或点 停止 可随时中断。")
        self.ensure_game_running(ask_launch)
        self.open_settings()
        # 先读当前特工档案
        self.goto_tab("控制", "操作")
        profile_name = self.read_agent_profile_name()
        self.store.set_active(profile_name)
        self._log(f"当前特工档案：{profile_name}")
        plan = [
            ("通用", [""]),
            ("控制", CONTROL_SUBTABS),
            ("准星", CROSSHAIR_SUBTABS),  # v4.1：准星 4 个子页分开跑（v4 只跑一遍，读不到主要/开镜/狙击页）
            ("画面", VIDEO_SUBTABS),
            ("音频", AUDIO_SUBTABS),
            ("观战", SPECTATE_SUBTABS),  # v4.1：观战 通用/控制 分开跑（K59+ 项在控制子页）
        ]
        # 跨子页累积的已识别值：ADS 镜像判定要 C05（通用子页）+ C09（开镜瞄准子页）两个值，
        # 单遍的 found 凑不齐，必须跨遍累积。
        found_all = {}
        report = {"profile": profile_name, "found": 0, "missing": [],
                  "blocked": [], "unmatched": [], "dropdown_options": {}}
        for main_tab, subs in plan:
            if self._stop or self._poll_stop_key():
                break
            for sub in subs:
                if self._stop or self._poll_stop_key():
                    break
                self._status(f"正在识别：{main_tab} {sub}")
                self._log(f"--- 识别 {main_tab} / {sub or '全部'} ---")
                if not self.goto_tab(main_tab, sub):
                    self._log(f"没找到 {main_tab}/{sub}，跳过。")
                    continue
                want = [d[0] for d in SETTINGS_DEF
                        if d[1] == main_tab and (not sub or d[2] == sub)
                        and d[6] not in ("action", "mirror")]
                self.timer.start("翻页+截图")
                shots = self.capture_all_screens()
                self.timer.stop()
                self.timer.start("OCR+匹配")
                found, unmatched = self.recognize_images(shots, want)
                self.timer.stop()
                # 准星 ADS 镜像区：使用高级选项开（C05，通用子页读到）且开镜使用基础准星关
                # （C09，开镜瞄准子页读到）时，开镜瞄准子页有第二套同名行。只在开镜瞄准子页
                # 这一遍跑（此时 _last_words 正是该子页的截图），整页匹配，不按分区标题切分
                # （开镜瞄准页没有“瞄准”分区标题，v4 的切分法在该页永远触发不了）。
                # 注意：先把本遍 found 并入 found_all 再判定——C09 就是本遍读到的。
                found_all.update(found)
                if main_tab == "准星" and sub == "开镜瞄准" \
                        and found_all.get("C05", {}).get("value") == "开" \
                        and found_all.get("C09", {}).get("value") == "关":
                    ads = self._match_crosshair_ads(shots, whole_page=True)
                    for aid, info in ads.items():
                        found[aid] = info
                    found_all.update(found)
                for item_id, info in found.items():
                    self.store.set(item_id, info["value"], edited=False,
                                   conf=info["conf"], profile=profile_name)
                report["found"] += len(found)
                report["unmatched"] += unmatched
                self._log(f"{main_tab}/{sub or '全部'}：{len(shots)} 屏，识别到 {len(found)} 项。")
                # v4.3：停了就不再做第二遍重扫与下拉枚举，直接出子页循环
                # （外层循环顶部同样会停；随后关设置并保存已识别的部分结果）。
                if self._stop or self._poll_stop_key():
                    break
                # 完整性对账 + 第二遍
                missing = [i for i in want if i not in found]
                if missing:
                    self._log(f"缺 {len(missing)} 项，第二遍重扫：{missing}")
                    shots2 = self.capture_all_screens()
                    found2, _ = self.recognize_images(shots2, missing)
                    for item_id, info in found2.items():
                        self.store.set(item_id, info["value"], edited=False,
                                       conf=info["conf"], profile=profile_name)
                    report["found"] += len(found2)
                    missing = [i for i in missing if i not in found2]
                # 缺失分类：前置未开 vs 真没找到
                for item_id in missing:
                    blocked_by = []
                    for gate, req in DEPENDENCIES.get(item_id, []):
                        gv = found.get(gate, {}).get("value")
                        if gv is not None and gv != req:
                            blocked_by.append(f"{BY_ID[gate][4]}={gv}（需{req}）")
                    if blocked_by:
                        report["blocked"].append((item_id, "；".join(blocked_by)))
                    else:
                        report["missing"].append(item_id)
                # 完整模式：点开下拉枚举选项
                if self.full_dropdowns:
                    for item_id, info in list(found.items()):
                        if BY_ID.get(item_id, (None,) * 7)[6] == "choice":
                            opts, sel = self.enumerate_dropdown(item_id, info)
                            if opts:
                                report["dropdown_options"][item_id] = opts
                                self._log(f"下拉 [{BY_ID[item_id][4]}] 选项：{opts}，当前：{sel}")
        self.close_settings()
        self.store.save()
        self.timer.stop()
        report["timings"] = self.timer.report()
        self._log(f"识别完成：{report['found']} 项；未找到 {len(report['missing'])} 项；"
                  f"前置未开 {len(report['blocked'])} 项。{report['timings']}")
        self.last_report = report
        self._status("识别完成")
        return report

    def _match_crosshair_ads(self, images, whole_page=False):
        """瞄准（ADS）区第二套同名行：按分区标题切分，存为 ADS:<id>。
        whole_page=True：整页都是 ADS 行（开镜瞄准子页），不按分区标题切分——
        该子页没有“瞄准”分区标题，旧切分法永远触发不了。v4.1 新增。"""
        ads_found = {}
        headers = {"准星配置文件": "profile", "通用": "general", "主准星": "primary",
                   "瞄准": "ads", "狙击镜": "sniper"}
        base_ids = [f"C{i:02d}" for i in range(10, 41)]
        section = "ads" if whole_page else None
        for img, words in getattr(self, "_last_words", []):
            words = [w for w in words if w["conf"] >= 0.35]
            for row in cluster_rows(words, img.size[1]):
                line = "".join(w["text"] for w in row)
                nline = _norm_text(line)
                hit = None
                for hname, sec in headers.items():
                    if nline == _norm_text(hname):
                        hit = sec
                        break
                if hit:
                    section = hit
                    continue
                if section != "ads":
                    continue
                m = match_name(line, [BY_ID[i] for i in base_ids])
                if not m:
                    continue
                base_id = m[0]
                aid = "ADS:" + base_id
                if aid in ads_found:
                    # 同名多项（内线/外线各一个“允许垂直缩放”）：取尚未认领的同名项。
                    same = [i for i in base_ids
                            if _norm_text(BY_ID[i][4]) == _norm_text(BY_ID[base_id][4])
                            and ("ADS:" + i) not in ads_found]
                    if not same:
                        continue
                    base_id = same[0]
                    aid = "ADS:" + base_id
                d = BY_ID[base_id]
                name_end_x = 0
                for w in row:
                    if _norm_text(w["text"]) and _norm_text(w["text"]) in _norm_text(d[4]):
                        name_end_x = max(name_end_x, w["x"] + w["w"])
                val, conf, detail = parse_row_value(base_id, d[6], row, name_end_x, img)
                if val is not None:
                    right = [w for w in row if w["x"] > name_end_x + 10]
                    vx, vy = (right[0]["x"] + right[0]["w"] // 2,
                              right[0]["y"] + right[0]["h"] // 2) if right else (0, 0)
                    ads_found[aid] = {"value": val, "conf": float(conf),
                                      "x": int(name_end_x + _sx(img.size[0], 60)),
                                      "y": int(sum(w["y"] for w in row) / len(row)),
                                      "vx": vx, "vy": vy, "detail": "ADS 镜像区"}
        return ads_found

    def enumerate_dropdown(self, item_id, info):
        """点开下拉，读全部选项 + 亮度判定选中项，再点已选中项关闭（不改值）。
        返回 (options, selected)。
        分段按钮（segmented）没有下拉可点：选项就是 OPTIONS 表里的两项，
        直接返回，不许点行中央（会误触另一半）。"""
        if CONTROL_FORM.get(item_id) == "segmented":
            return list(OPTIONS.get(item_id) or []), info["value"]
        try:
            self.driver.click(info["vx"], info["vy"])
            time.sleep(0.7)
            img = self.driver.screenshot()
            import numpy as np
            words = [w for w in self._ocr.ocr_image(np.array(img)) if w["conf"] >= 0.35]
            opts = OPTIONS.get(item_id) or []
            found_opts = []
            # 下拉弹出区域：行上下约半屏内的词，按 y 分组（范围随分辨率缩放）
            near = [w for w in words
                    if abs((w["y"] + w["h"] // 2) - info["vy"]) <= _sy(img.size[1], 500)]
            rows = cluster_rows(near, img.size[1])
            arr = np.asarray(img.convert("L"))
            for row in rows:
                line = "".join(w["text"] for w in row)
                if not line.strip():
                    continue
                cand = line
                if opts:
                    best = None
                    for o in opts:
                        r = _lcs_ratio(_norm_text(cand), _norm_text(o))
                        if r >= 0.8 and (best is None or r > best[1]):
                            best = (o, r)
                    if best:
                        cand = best[0]
                    else:
                        continue
                cy = int(sum(w["y"] + w["h"] // 2 for w in row) / len(row))
                cx = int(sum(w["x"] + w["w"] // 2 for w in row) / len(row))
                y0, y1 = max(0, cy - _sy(arr.shape[0], 4)), min(arr.shape[0], cy + _sy(arr.shape[0], 5))
                x0, x1 = max(0, cx - _sx(arr.shape[1], 12)), min(arr.shape[1], cx + _sx(arr.shape[1], 13))
                bright = float(arr[y0:y1, x0:x1].mean()) if y1 > y0 and x1 > x0 else 0.0
                found_opts.append((bright, cand, cx, cy))
            if not found_opts:
                # 关下拉：再点一次行
                self.driver.click(info["vx"], info["vy"])
                time.sleep(0.5)
                return [], info["value"]
            found_opts.sort(reverse=True)
            selected = found_opts[0][1]
            # 点已选中项关闭（不改值）
            self.driver.click(found_opts[0][2], found_opts[0][3])
            time.sleep(0.5)
            options = [c for _, c, _, _ in sorted(found_opts, key=lambda t: t[3])]
            return options, selected
        except Exception as e:
            self._log(f"枚举下拉 [{item_id}] 出错：{e}")
            return [], info["value"]

    # ---------- 套用 ----------
    def _same_value(self, kind, cur, want, item_id):
        if cur is None:
            return False
        if kind == "key":
            # v4.2 双槽位：按“主|副”逐槽比较；单个值 = 只有主槽；空槽 = 未绑定。
            # 两槽都一致才算一致。normalize_key_value("") 返回 ""（未绑定是合法状态）。
            def _slots(v):
                parts = str(v).split("|") if "|" in str(v) else [str(v)]
                parts = [normalize_key_value(p) if p != "" else "" for p in parts]
                while len(parts) < 2:
                    parts.append("")
                return parts[:2]
            return _slots(cur) == _slots(want)
        if kind == "slider":
            try:
                rng = SLIDER_RANGES.get(item_id)
                eps = 0.5 * (10 ** -rng[2]) if rng else 0.01
                return abs(float(str(cur).replace(",", "")) - float(str(want))) <= eps
            except (ValueError, TypeError):
                return str(cur).strip() == str(want).strip()
        if item_id in ("C11", "C44"):
            return str(cur).strip().upper() == str(want).strip().upper()
        return _norm_text(str(cur)) == _norm_text(str(want))

    def _reread_row(self, item_id, y_hint, want=None, kind=None):
        """重读某一行当前值：裁 y 附近 ±1 行高的带子 OCR（小图，快）。带宽随分辨率缩放。
        v4.2 校验误报修复：
        (a) 带子匹配不到时，改用整屏 read_screen_image(img, [item_id]) 再读一次（小图 OCR
            脆弱、或界面还没刷新完时兜底）；
        (b) want/kind 给出时，第一次读到的值与 want 不符（或读不到），等 0.8 秒再读一次
            （只重试一次），返回最终值。失败详情仍由 _apply_one 原样上报。"""
        def _read_once():
            img = self.driver.screenshot()
            w, h = img.size
            y0 = max(0, int(y_hint) - _sy(h, 34))
            y1 = min(h, int(y_hint) + _sy(h, 35))
            crop = img.crop((0, y0, w, y1))
            import numpy as np
            words = [x for x in self._ocr.ocr_image(np.array(crop)) if x["conf"] >= 0.35]
            for x in words:
                x["y"] += y0
            # v4.2 根因修复：同上，_match_words 返回 3 元组；v4.1 按 2 个解包，
            # ValueError 被 except 吞掉、_reread_row 永远返回 (None, None)，
            # 所以套用校验永远失败（用户报的“0 成功 4 失败，游戏里其实都改好了”）。
            f, _, _ = self._match_words(img, words, [item_id])
            if item_id in f:
                return f[item_id]["value"], f[item_id]
            # 兜底：整屏重读（小带子 OCR 读不到/读错时）
            f2, _ = self.read_screen_image(img, [item_id])
            if item_id in f2:
                return f2[item_id]["value"], f2[item_id]
            return None, None
        try:
            value, info = _read_once()
        except Exception:
            return None, None
        if want is not None and kind is not None:
            if value is None or not self._same_value(kind, value, want, item_id):
                time.sleep(0.8)
                try:
                    value, info = _read_once()
                except Exception:
                    return None, None
        return value, info

    def _set_slider(self, item_id, want, info):
        """滑条三法：1) 点数字直接输入；2) 视觉定位滑轨拖动手柄；3) 按误差微调拖动。
        每步都回读校验，最多 3 次，直到数值吻合。返回 (ok, 最终值)。"""
        rng = SLIDER_RANGES.get(item_id)
        lo, hi, dec = rng if rng else (0, 100, 2)
        eps = 0.5 * (10 ** -dec)
        try:
            target = float(str(want))
        except ValueError:
            return False, None
        # 法 1：点数字输入
        for attempt in range(3):
            if attempt == 0:
                self.driver.click(info["vx"], info["vy"])
                time.sleep(0.4)
                self.driver.hotkey("ctrl", "a")
                self.driver.type_text(str(want))
                self.driver.press("enter")
                time.sleep(0.5)
            else:
                # 法 2/3：拖动（首用全量拖动，后用误差微调）
                img = self.driver.screenshot()
                geo = find_slider_geometry(img, info["vy"],
                                           info["vx"] + _sx(img.size[0], 30),
                                           img.size[0] - _sx(img.size[0], 20))
                if geo is None:
                    self._log(f"滑条 [{item_id}] 未定位到滑轨，放弃拖动。")
                    break
                tl, tr, hx = geo
                if attempt == 1:
                    tx = value_to_x(target, lo, hi, tl, tr)
                else:
                    got, _ = self._reread_row(item_id, info["vy"])
                    try:
                        cur = float(str(got))
                    except (TypeError, ValueError):
                        break
                    if abs(cur - target) <= eps:
                        return True, got
                    dx = int((target - cur) / (hi - lo) * (tr - tl))
                    tx = hx + dx
                self.driver.drag(hx, info["vy"], max(tl, min(tr, tx)), info["vy"], duration=0.4)
                time.sleep(0.5)
            got, _ = self._reread_row(item_id, info["vy"], want=want, kind="slider")
            if got is not None:
                try:
                    if abs(float(str(got).replace(",", "")) - target) <= eps:
                        return True, got
                except ValueError:
                    pass
            self._log(f"滑条 [{item_id}] 第 {attempt + 1} 次未吻合（目标 {want}，读到 {got}），重试。")
        return False, got if 'got' in dir() else None

    def _set_key(self, item_id, want, info):
        """点值格 -> 按键/鼠标 -> 读回校验。失败返回 (False, 原因)。
        v4.2 双槽位：want 是“主|副”；主格 vx,vy 设主，副格 vx2,vy2 设副。
        某槽目标为空时：该槽当前已绑就点开按 Delete 解绑，已空就跳过（绝不碰它）。
        副格中心缺失时按实拍格心距 0.165w 估算（识别时已补，见 _match_words）。
        回读传 want/kind="key"，读不到/读不符时 0.8 秒后重试一次（修 4）。"""
        def _bind_slot(x, y, slot_want, cur_slot):
            """设一个槽。返回 (ok, 原因)。"""
            if slot_want == "":
                if cur_slot in ("", None):
                    return True, ""
                self.driver.click(x, y)
                time.sleep(0.4)
                self.driver.press("delete")
                time.sleep(0.4)
                return True, ""
            want_n = normalize_key_value(str(slot_want))
            if want_n is None:
                return False, f"不支持的按键：{slot_want}"
            self.driver.click(x, y)
            time.sleep(0.4)
            parts = want_n.split("+")
            if len(parts) == 1:
                self._send_single_key(parts[0])
            else:
                keys = []
                for p in parts:
                    k = KEY_SEND.get(p)
                    if k and k[0] == "key":
                        keys.append(k[1])
                    elif p in ("左 Ctrl", "右 Ctrl"):
                        keys.append("ctrl")
                    elif p in ("左 Shift", "右 Shift"):
                        keys.append("shift")
                    elif p in ("左 Alt", "右 Alt"):
                        keys.append("alt")
                if keys:
                    self.driver.hotkey(*keys)
            time.sleep(0.4)
            return True, ""

        w_parts = str(want).split("|") if "|" in str(want) else [str(want)]
        while len(w_parts) < 2:
            w_parts.append("")
        cur = str(info.get("value", ""))
        c_parts = cur.split("|") if "|" in cur else [cur]
        while len(c_parts) < 2:
            c_parts.append("")
        vx, vy = info["vx"], info["vy"]
        img_w = self.driver.size()[0]
        vx2 = info.get("vx2") or min(vx + int(img_w * 0.165), int(img_w * 0.68))
        vy2 = info.get("vy2", vy)
        ok, why = _bind_slot(vx, vy, w_parts[0], c_parts[0])
        if not ok:
            return False, why
        ok, why = _bind_slot(vx2, vy2, w_parts[1], c_parts[1])
        if not ok:
            return False, "副格：" + why
        got, _ = self._reread_row(item_id, vy, want=want, kind="key")
        return (got is not None and self._same_value("key", got, want, item_id)), got

    def _send_single_key(self, key_name):
        k = KEY_SEND.get(key_name)
        if k is None:
            # 字母/数字/F 键直接按
            self.driver.press(key_name.lower())
            return
        if k[0] == "key":
            self.driver.press(k[1])
        elif k[0] == "mouse":
            if k[1] in ("x1", "x2"):
                # v4.5：侧键不走 pyautogui.click（它只认 left/middle/right，
                # 传 x1/x2 会抛 ValueError 杀死引擎线程）。改走 Win32 直发。
                self.driver.click_xbutton(self.driver.size()[0] // 2,
                                          self.driver.size()[1] // 2, k[1])
            else:
                self.driver.click(self.driver.size()[0] // 2, self.driver.size()[1] // 2,
                                  button=k[1])
        elif k[0] == "wheel":
            self.driver.scroll(k[1])

    def _set_toggle(self, item_id, want, info):
        try:
            img = self.driver.screenshot()
            import numpy as np
            band = img.crop((0, max(0, info["vy"] - _sy(img.size[1], 25)),
                             img.size[0], info["vy"] + _sy(img.size[1], 26)))
            words = [w for w in self._ocr.ocr_image(np.array(band)) if w["conf"] >= 0.35]
            for w in words:
                if w["text"] == want:
                    self.driver.click(w["x"] + w["w"] // 2, info["vy"])
                    time.sleep(0.5)
                    got, _ = self._reread_row(item_id, info["vy"], want=want, kind="toggle")
                    return (got == want), got
            return False, None
        except Exception as e:
            self._log(f"改开关 [{item_id}] 出错：{e}")
            return False, None

    def _set_choice(self, item_id, want, info):
        """改选项：按控件形态分流（CONTROL_FORM）。
        segmented（双段按钮，如 G07/G08/K09/V05）：两选项已并排显示在行上，
        直接点目标选项的文字，再回读校验——绝不点行中央（会误触另一半），
        绝不走“点开下拉”流程（根本没有下拉）。
        unknown（形态待核实，如 K20/K21/K22/K23/K34/G19）：先试分段路径
        （行带里能直接看到目标选项文字就点它），找不到再退回下拉流程。
        dropdown（真下拉 ▼）：点行打开下拉 → 在展开列表里点目标选项 → 回读校验。"""
        import numpy as np
        form = CONTROL_FORM.get(item_id, "dropdown")
        try:
            if form in ("segmented", "unknown"):
                img = self.driver.screenshot()
                words = [w for w in self._ocr.ocr_image(np.array(img))
                         if w["conf"] >= 0.35]
                target = self._find_option_word(words, want, info["vy"],
                                                band=_sy(img.size[1], 40))
                if target is not None:
                    self.driver.click(target["x"] + target["w"] // 2,
                                      target["y"] + target["h"] // 2)
                    time.sleep(0.5)
                    got, _ = self._reread_row(item_id, info["vy"], want=want, kind="choice")
                    if got is not None and self._same_value("choice", got, want, item_id):
                        return True, got
                    # 点了目标侧但回读不对：可能是形态判断错了，继续走下拉流程再试
                    self._log(f"分段按钮 [{item_id}] 点目标侧后回读 {got}，改走下拉流程。")
                elif form == "segmented":
                    self._log(f"分段按钮 [{item_id}] 行带里没找到选项“{want}”，改走下拉流程兜底。")
            # 下拉流程（form == dropdown，或上面两路未成功）
            self.driver.click(info["vx"], info["vy"])
            time.sleep(0.7)
            img = self.driver.screenshot()
            words = [w for w in self._ocr.ocr_image(np.array(img)) if w["conf"] >= 0.35]
            target = self._find_option_word(words, want, info["vy"],
                                            band=_sy(img.size[1], 500))
            if target is None:
                self.driver.press("esc")
                time.sleep(0.4)
                return False, None
            self.driver.click(target["x"] + target["w"] // 2,
                              target["y"] + target["h"] // 2)
            time.sleep(0.5)
            got, _ = self._reread_row(item_id, info["vy"], want=want, kind="choice")
            return (got is not None and self._same_value("choice", got, want, item_id)), got
        except Exception as e:
            self._log(f"改下拉 [{item_id}] 出错：{e}")
            return False, None

    def _find_option_word(self, words, want, vy, band):
        """在 |词中心 y - vy| <= band 的带子里找目标选项词（精确 → LCS>=0.8）。
        找到返回词 dict，找不到返回 None。"""
        want_n = _norm_text(str(want))
        near = [w for w in words if abs((w["y"] + w["h"] // 2) - vy) <= band]
        for w in near:
            if _norm_text(w["text"]) == want_n:
                return w
        best = None
        for w in near:
            r = _lcs_ratio(_norm_text(w["text"]), want_n)
            if r >= 0.8 and (best is None or r > best[1]):
                best = (w, r)
        return best[0] if best else None

    def _set_hex(self, item_id, want, info):
        try:
            self.driver.click(info["vx"], info["vy"])
            time.sleep(0.4)
            self.driver.hotkey("ctrl", "a")
            self.driver.type_text(str(want))
            self.driver.press("enter")
            time.sleep(0.5)
            got, _ = self._reread_row(item_id, info["vy"], want=want, kind="hex")
            return (got is not None and self._same_value("slider", got, want, item_id)), got
        except Exception as e:
            self._log(f"改颜色 [{item_id}] 出错：{e}")
            return False, None

    def _apply_one(self, item_id, want, info, known):
        """改一项并校验。先查依赖：前置不满足就跳过并给原因。"""
        base_id = item_id.split(":", 1)[-1]
        # v4.1 硬规则：永不应用项（V01 显示模式）——任何路径走到这里都直接跳过，
        # 绝不写进游戏（改全屏独占会让工具抓不到画面）。
        if base_id in NEVER_APPLY_IDS:
            return "skip", NEVER_APPLY_REASON.get(base_id, "永不应用项，套用时跳过")
        for gate, req in DEPENDENCIES.get(base_id, []):
            gv = known.get(gate)
            if gv is None:
                return "skip", f"前置项 {BY_ID[gate][4]} 未读到，无法确认"
            if gv != req:
                return "skip", f"前置条件未满足：{BY_ID[gate][4]} 当前 {gv}，需要 {req}"
        kind = BY_ID[base_id][6]
        if base_id in ("C11", "C44"):
            ok, got = self._set_hex(base_id, want, info)
        elif kind == "key":
            ok, got = self._set_key(base_id, want, info)
        elif kind == "slider":
            ok, got = self._set_slider(base_id, want, info)
        elif kind == "toggle":
            ok, got = self._set_toggle(base_id, want, info)
        elif kind == "choice":
            ok, got = self._set_choice(base_id, want, info)
        else:
            return "skip", f"类型 {kind} 不参与套用"
        if ok:
            known[base_id] = want
            return "ok", got
        return "fail", f"改后校验不通过（目标 {want}，读到 {got}）"

    def apply_all(self, ask_launch=None):
        """只改“已识别/已修改且与游戏当前值不同”的项；未知项一律跳过。
        返回报告 dict。"""
        self.timer = Timer()
        self.timer.start("套用总计")
        # v4.2：同 recognize_all，清停止标志 + 清 F9 残留位。
        self._stop = False
        self._prime_stop_key()
        self._log("开始套用到游戏。按 F9 或点 停止 可随时中断。")
        self.ensure_game_running(ask_launch)
        self.open_settings()
        profiles = [p for p in self.store.profile_names() if self.store.items(p)]
        report = {"applied": 0, "skipped": [], "failed": [], "timings": ""}
        if not profiles:
            self._log("没有已识别的设置可套用（档案全是空白）。先点“识别当前设置”。")
            return report
        for profile_name in profiles:
            if self._stop or self._poll_stop_key():
                break
            self._status(f"正在套用档案：{profile_name}")
            if not self.select_agent_profile(profile_name):
                report["failed"].append((f"档案:{profile_name}", "切不到该档案，整档跳过"))
                continue
            items = dict(self.store.items(profile_name))
            # 按标签页分组；页内 gate 项优先
            by_tab = {}
            for item_id, it in items.items():
                base_id = item_id.split(":", 1)[-1]
                # v4.1 硬规则：永不应用项（V01 显示模式）直接记跳过，不进套用分组，
                # 避免为它单独切标签页白跑一趟。
                if base_id in NEVER_APPLY_IDS:
                    report["skipped"].append(
                        (item_id, NEVER_APPLY_REASON.get(base_id, "永不应用项，套用时跳过")))
                    continue
                d = BY_ID.get(base_id)
                if not d:
                    continue
                key = (d[1], d[2])
                if item_id.startswith("ADS:"):
                    # ADS 镜像项住在开镜瞄准子页，不是主要子页（C10 的 subtab 是主要）。v4.1
                    key = (d[1], "开镜瞄准")
                by_tab.setdefault(key, []).append((item_id, it["value"]))
            for (tab, sub), lst in sorted(by_tab.items(),
                                          key=lambda kv: TAB_ORDER.index(kv[0][0])):
                if self._stop or self._poll_stop_key():
                    break
                lst.sort(key=lambda t: GATE_ORDER.index(t[0].split(":", 1)[-1])
                         if t[0].split(":", 1)[-1] in GATE_ORDER else 99)
                if not self.goto_tab(tab, sub):
                    for item_id, _ in lst:
                        report["failed"].append((item_id, f"打不开 {tab}/{sub}"))
                    continue
                known = {}
                pending = {i: v for i, v in lst}
                self._apply_tab(tab, sub, pending, known, report)
        self.close_settings()
        self.store.save()
        self.timer.stop()
        report["timings"] = self.timer.report()
        self._log(f"套用完成：改了 {report['applied']} 项；跳过 {len(report['skipped'])} 项；"
                  f"失败 {len(report['failed'])} 项。{report['timings']}")
        self.last_report = report
        self._status("套用完成")
        return report

    def _apply_tab(self, tab, sub, pending, known, report):
        """一页内逐屏扫描 + 就地改 + 校验；改完的项即时从 pending 去掉；
        全页翻完仍有剩余则回顶重扫一遍。"""
        want_ids = [i for i in pending]
        self.driver.scroll_page(+1)
        time.sleep(0.05)
        self.driver.scroll_page(+1)
        time.sleep(0.05)
        prev_thumb = None
        no_progress = 0
        hit_cap = True
        for _ in range(100):
            if self._stop or self._poll_stop_key() or not pending:
                break
            img = self.driver.screenshot()
            thumb = screen_thumb(img)
            if prev_thumb is not None and thumbs_similar(prev_thumb, thumb):
                # v4.3：容差到底判定 + 无进展计数（见 capture_all_screens）。
                # 画面无变化：跳过本屏 OCR，直接再滚一次。
                no_progress += 1
                if no_progress >= 3:
                    self._log(f"{tab}/{sub or '全部'} 连续 3 屏画面无变化，已翻到底。")
                    self._status("已翻到底")
                    hit_cap = False
                    break
                self.driver.scroll_page(-1)
                time.sleep(0.05)
                continue
            no_progress = 0
            prev_thumb = thumb
            self.timer.start("应用-扫描")
            found, _ = self.read_screen_image(img, [i for i in pending])
            self.timer.stop()
            # v4.3：OCR 返回后立即再查一次停止（OCR 本身约 1–2 秒，
            # 只靠循环顶部检查，停止延迟会拖满一批 OCR）。
            if self._stop or self._poll_stop_key():
                break
            for item_id, info in found.items():
                known[item_id.split(":", 1)[-1]] = info["value"]
                if item_id not in pending:
                    continue
                want = pending[item_id]
                if self._same_value(BY_ID[item_id.split(":", 1)[-1]][6],
                                    info["value"], want, item_id):
                    del pending[item_id]
                    continue
                self.timer.start("应用-操作+校验")
                # v4.5：单项异常绝不能杀死整轮套用（v4.3 教训：侧键抛 ValueError 后
                # 引擎线程直接死亡、界面卡在半途）。异常记为该项失败，继续下一项。
                try:
                    status, detail = self._apply_one(item_id, want, info, known)
                except Exception as e:
                    status, detail = "fail", f"套用出错：{e}"
                self.timer.stop()
                if status == "ok":
                    report["applied"] += 1
                    del pending[item_id]
                    self._log(f"已改 [{BY_ID[item_id.split(':', 1)[-1]][4]}] -> {want}")
                elif status == "skip":
                    report["skipped"].append((item_id, str(detail)))
                    del pending[item_id]
                else:
                    report["failed"].append((item_id, str(detail)))
                    del pending[item_id]
            if pending:
                self.driver.scroll_page(-1)
                time.sleep(0.05)
        if hit_cap and not self._stop and pending:
            self._log(f"警告：{tab}/{sub or '全部'} 套用翻页已达上限 100 屏但未到底，可能漏行。")
        # 第二遍：回顶重扫仍未找到的
        if pending:
            self._log(f"{tab}/{sub or '全部'} 第二遍重扫剩余 {len(pending)} 项。")
            self.driver.scroll_page(+1)
            time.sleep(0.05)
            self.driver.scroll_page(+1)
            time.sleep(0.05)
            prev_thumb = None
            no_progress = 0
            hit_cap = True
            for _ in range(100):
                if self._stop or self._poll_stop_key() or not pending:
                    break
                img = self.driver.screenshot()
                thumb = screen_thumb(img)
                if prev_thumb is not None and thumbs_similar(prev_thumb, thumb):
                    # v4.3：容差到底判定 + 无进展计数（见 capture_all_screens）。
                    no_progress += 1
                    if no_progress >= 3:
                        self._log(f"{tab}/{sub or '全部'} 第二遍连续 3 屏画面无变化，已翻到底。")
                        self._status("已翻到底")
                        hit_cap = False
                        break
                    self.driver.scroll_page(-1)
                    time.sleep(0.05)
                    continue
                no_progress = 0
                prev_thumb = thumb
                found, _ = self.read_screen_image(img, [i for i in pending])
                # v4.3：OCR 返回后立即再查一次停止。
                if self._stop or self._poll_stop_key():
                    break
                for item_id, info in found.items():
                    known[item_id.split(":", 1)[-1]] = info["value"]
                    if item_id not in pending:
                        continue
                    want = pending[item_id]
                    if self._same_value(BY_ID[item_id.split(":", 1)[-1]][6],
                                        info["value"], want, item_id):
                        del pending[item_id]
                        continue
                    status, detail = self._apply_one(item_id, want, info, known)
                    if status == "ok":
                        report["applied"] += 1
                    elif status == "skip":
                        report["skipped"].append((item_id, str(detail)))
                    else:
                        report["failed"].append((item_id, str(detail)))
                    del pending[item_id]
                if pending:
                    self.driver.scroll_page(-1)
                    time.sleep(0.05)
            if hit_cap and not self._stop and pending:
                self._log(f"警告：{tab}/{sub or '全部'} 第二遍翻页已达上限 100 屏但未到底，可能漏行。")
        for item_id in list(pending):
            if self._stop:
                # v4.3：停了不算失败——剩余项只是没来得及处理，下次套用再处理，
                # 不记“翻到底也没找到该行”（否则按一次停止会误报一堆失败）。
                continue
            report["failed"].append((item_id, "翻到底也没找到该行"))
            del pending[item_id]


# ---------------- 离线自测（不碰游戏；测试集与内置自测共用） ----------------
def _cmp_norm(s):
    """自测比对归一：去空格、× 换 x、千分位逗号与小数点都去掉。
    “1,920 x 1,080”与 OCR 读出的“1,920 × 1.080”是同一个值，不算错。"""
    return str(s).strip().lower().replace("×", "x").replace(" ", "") \
        .replace(",", "").replace(".", "")


def selftest_on_images(image_paths, truth=None):
    """对一组截图跑识别管线；truth 为 {basename: {item_id: value}} 时统计准确率。
    返回 (per_file, summary)。"""
    store = ProfileStore()
    eng = AIEngine(store, None, None, ocr_workers=4)
    per_file = []
    tot_right = tot_wrong = tot_missed = 0
    for path in image_paths:
        res = eng.recognize_image_file(path)
        entry = {"file": res["file"], "found": len(res["found"]),
                 "unmatched": res["unmatched"][:10]}
        if truth and res["file"] in truth:
            t = truth[res["file"]]
            right = wrong = missed = 0
            details = []
            for item_id, want_raw in t.items():
                # truth 值可以是字符串（精确比对）或 {"value":..,"tol":..}（数值容差比对，
                # 用于音频滑条这类手柄位置估算值）
                if isinstance(want_raw, dict):
                    want = str(want_raw.get("value"))
                    tol = float(want_raw.get("tol", 0))
                else:
                    want = str(want_raw)
                    tol = 0.0
                got = res["found"].get(item_id, {}).get("value")
                if got is None:
                    missed += 1
                    details.append((item_id, "漏", want, None))
                    continue
                ok = False
                if tol > 0:
                    try:
                        ok = abs(float(str(got)) - float(want)) <= tol
                    except ValueError:
                        ok = _cmp_norm(got) == _cmp_norm(want)
                elif BY_ID.get(item_id, (None,) * 7)[6] == "slider":
                    # 滑杆值按数值比：读到 "1.0" 而真值是 "1" 只是显示格式不同，不算错。
                    # 容差取 max(小数位步长, 量程的 1%)——手柄估算值带像素量化误差，
                    # 1% 是 3px 级的量化容差；数字直读的值本身是精确的，不受影响。
                    try:
                        rng = SLIDER_RANGES.get(item_id)
                        eps = (10 ** -rng[2]) if rng else 0.01
                        if rng:
                            eps = max(eps, (rng[1] - rng[0]) * 0.01)
                        ok = abs(float(str(got)) - float(want)) <= eps + 1e-9
                    except (ValueError, TypeError):
                        ok = _cmp_norm(got) == _cmp_norm(want)
                else:
                    ok = _cmp_norm(got) == _cmp_norm(want)
                    if not ok:
                        # 英文真值 vs 中文识别值：按 OPTIONS_EN 换算后比对
                        en_opts = OPTIONS_EN.get(item_id)
                        opts = OPTIONS.get(item_id)
                        if en_opts and opts and want in en_opts:
                            ok = str(got).strip() == opts[en_opts.index(want)]
                        elif en_opts and opts and str(got).strip() in en_opts:
                            ok = opts[en_opts.index(str(got).strip())] == want
                if ok:
                    right += 1
                else:
                    wrong += 1
                    details.append((item_id, "错", want, got))
            entry.update({"truth_total": len(t), "right": right, "wrong": wrong,
                          "missed": missed, "details": details})
            tot_right += right; tot_wrong += wrong; tot_missed += missed
        per_file.append(entry)
    total = tot_right + tot_wrong + tot_missed
    summary = {"files": len(image_paths), "right": tot_right, "wrong": tot_wrong,
               "missed": tot_missed,
               "rate": round(tot_right / total, 4) if total else None}
    return per_file, summary


# ---------------- 界面（游戏内设置 1:1：标签页/分区/顺序/配色） ----------------
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import tkinter.font as tkfont


# ---------------- 点按录入键位格 / 胶囊按钮（v4.2） ----------------
_MOD_KEYSYMS = {"Shift_L": "左 Shift", "Shift_R": "右 Shift",
                "Control_L": "左 Ctrl", "Control_R": "右 Ctrl",
                "Alt_L": "左 Alt", "Alt_R": "右 Alt"}
_KEYSYM_NAMES = {
    "space": "空格", "Return": "Enter", "BackSpace": "Backspace",
    "Tab": "Tab", "Caps_Lock": "Caps Lock",
    "Up": "上箭头", "Down": "下箭头", "Left": "左箭头", "Right": "右箭头",
    "Prior": "Page Up", "Next": "Page Down", "Print": "Print Screen",
    "Scroll_Lock": "Scroll Lock", "Pause": "Pause",
    "Insert": "Insert", "Home": "Home", "End": "End",
    "comma": "逗号", "period": "句号", "semicolon": "分号",
    "minus": "减号", "equal": "等号",
    "KP_0": "小键盘0", "KP_1": "小键盘1", "KP_2": "小键盘2",
    "KP_3": "小键盘3", "KP_4": "小键盘4", "KP_5": "小键盘5",
    "KP_6": "小键盘6", "KP_7": "小键盘7", "KP_8": "小键盘8",
    "KP_9": "小键盘9", "KP_Add": "小键盘+", "KP_Subtract": "小键盘-",
    "KP_Multiply": "小键盘*", "KP_Divide": "小键盘/", "KP_Decimal": "小键盘.",
}


# Windows 虚拟键码 -> 键名（v4.3，点按录入的 base 键名优先用 keycode 查表）。
# keysym 是随键盘布局推导出的字符，真机上与物理按键可能不一致
# （用户按 V 却拿到 keysym 'a'）；keycode 是物理按键的虚拟键码，与布局无关。
# 数字 0x30–0x39、字母 0x41–0x5A、F1–F12 0x70–0x7B、小键盘 0x60–0x69 用区间推导，
# 不逐条列出。名字一律用词表里的中文键名（normalize_key_value 能认）。
_VK_NAMES = {
    0x20: "空格",
    0x08: "Backspace", 0x09: "Tab", 0x0D: "Enter", 0x1B: "Esc", 0x2E: "Delete",
    0x14: "Caps Lock", 0x90: "Num Lock", 0x91: "Scroll Lock", 0x13: "Pause",
    0x21: "Page Up", 0x22: "Page Down", 0x23: "End", 0x24: "Home",
    0x2D: "Insert", 0x2C: "Print Screen",
    0x25: "左箭头", 0x26: "上箭头", 0x27: "右箭头", 0x28: "下箭头",
    0xBC: "逗号", 0xBE: "句号", 0xBA: "分号", 0xBD: "减号", 0xBB: "等号",
    0xA0: "左 Shift", 0xA1: "右 Shift",
    0xA2: "左 Ctrl", 0xA3: "右 Ctrl",
    0xA4: "左 Alt", 0xA5: "右 Alt",
}
_VK_MODS = frozenset((0xA0, 0xA1, 0xA2, 0xA3, 0xA4, 0xA5))
_MOUSE_BUTTON_NAMES = {1: "鼠标左键", 2: "鼠标中键", 3: "鼠标右键",
                       4: "鼠标侧键1", 5: "鼠标侧键2"}


class KeyCaptureEntry(ttk.Entry):
    """点按录入键位格（v4.2 修 6）：点一下格子进入录入态（显示“按下按键…”），
    随后按下的第一个按键或鼠标点击即被录入为键位，像游戏里改键一样。
    点格子那一下本身不被录入（ButtonRelease 后才开始监听）。
    Esc 取消（恢复旧值），Delete 清空（解绑）。录入完成/清空时调 on_capture(value)。
    实现：录入态 grab_set() 模态抓取（只在本窗口内有效，不装全局钩子），
    任何键/鼠标都先到本格；组合键靠修饰键 pending + 300ms 定时收尾
    （只按修饰键本身时 300ms 后按单修饰键录入）。
    局限：滚轮只认 Windows 的 <MouseWheel>（Linux 下滚轮是 Button-4/5，
    会被认成侧键）。
    v4.3：修饰键只取本次真实按下的 pending（不再用 event.state 位补，
    旧位补会在 grab 下凭空补出没按过的“左 Alt”）；base 键名优先用 Windows
    虚拟键码 keycode 查表（keysym 随键盘布局变化会错，如 V 变 A），查不到
    再回退 keysym；每次录入成功记调试日志（keysym/keycode/state -> 合成值）。"""
    def __init__(self, master, on_capture=None, **kw):
        super().__init__(master, **kw)
        self._on_capture = on_capture
        self._capturing = False
        self._arming = False
        self._old_value = ""
        self._pending_mods = []   # 已按下的修饰键名（左 Ctrl 等）
        self._mod_timer = None
        self.bind("<Button-1>", self._on_press, add="+")
        self.bind("<Button-2>", self._on_press, add="+")
        self.bind("<Button-3>", self._on_press, add="+")
        self.bind("<Button-4>", self._on_press, add="+")
        self.bind("<Button-5>", self._on_press, add="+")
        self.bind("<ButtonRelease>", self._on_release, add="+")
        self.bind("<MouseWheel>", self._on_wheel, add="+")
        self.bind("<Key>", self._on_key, add="+")
        self.bind("<FocusOut>", self._on_focus_out, add="+")

    def stored_value(self):
        """_collect/_widget_value 读值时用：录入态返回旧值，
        不把“按下按键…”当成键位存进去。"""
        return self._old_value if self._capturing else self.get()

    def _start_capture(self):
        self._capturing = True
        self._pending_mods = []
        self._old_value = self.get()
        self.delete(0, "end")
        self.insert(0, "按下按键…")
        try:
            self.focus_set()
            self.grab_set()
        except Exception:
            pass

    def _end_capture(self, value):
        """value=None 取消（恢复旧值，不回调）；value="" 清空（解绑，回调）。"""
        self._cancel_mod_timer()
        self._capturing = False
        self._pending_mods = []
        try:
            self.grab_release()
        except Exception:
            pass
        self.delete(0, "end")
        if value is None:
            self.insert(0, self._old_value)
        else:
            self.insert(0, value)
            if self._on_capture is not None:
                self._on_capture(value)

    def _cancel_mod_timer(self):
        if self._mod_timer is not None:
            try:
                self.after_cancel(self._mod_timer)
            except Exception:
                pass
            self._mod_timer = None

    def _finish_modifier_only(self):
        self._mod_timer = None
        if not self._capturing or not self._pending_mods:
            return
        norm = normalize_key_value("+".join(self._compose_mods()))
        self._end_capture(norm if norm is not None else None)

    def _compose_mods(self):
        """只用本次录入里真实按下的修饰键（_pending_mods）拼修饰前缀；
        同一修饰键族去重，顺序 Ctrl/Shift/Alt。
        v4.3：去掉 event.state 位补——真机上 grab 下 state 修饰位不可靠，
        会凭空补出没按过的“左 Alt”（V 录成“左 Alt+A”的 phantom 修饰键来源）。"""
        fams = {"Ctrl": None, "Shift": None, "Alt": None}
        for m in self._pending_mods:
            if m.endswith(" Ctrl"):
                fams["Ctrl"] = m
            elif m.endswith(" Shift"):
                fams["Shift"] = m
            elif m.endswith(" Alt"):
                fams["Alt"] = m
        return [fams[k] for k in ("Ctrl", "Shift", "Alt") if fams[k]]

    @staticmethod
    def _keysym_to_name(ks):
        if ks in _KEYSYM_NAMES:
            return _KEYSYM_NAMES[ks]
        if len(ks) == 1 and ks.isalnum():
            return ks.upper()
        if ks.startswith("F") and ks[1:].isdigit() and 1 <= int(ks[1:]) <= 12:
            return ks
        if ks in KEY_EN_TO_CN or ks in KEY_VOCAB:
            return ks
        return None

    @staticmethod
    def _keycode_to_name(kc):
        """Windows 虚拟键码 -> 键名（v4.3，base 键名优先用 keycode）。
        keysym 是随键盘布局推导出的字符，真机上与物理按键可能不一致
        （用户按 V 却拿到 keysym 'a'）；keycode 是物理按键的虚拟键码，
        与布局无关。查不到返回 None（调用方回退 keysym）。"""
        if not kc:
            return None
        if kc in _VK_NAMES:
            return _VK_NAMES[kc]
        if 0x30 <= kc <= 0x39:
            return chr(kc)
        if 0x41 <= kc <= 0x5A:
            return chr(kc)
        if 0x70 <= kc <= 0x7B:
            return "F%d" % (kc - 0x70 + 1)
        if 0x60 <= kc <= 0x69:
            return "小键盘%d" % (kc - 0x60)
        return None

    def _log_capture(self, raw, value):
        """v4.3：每次录入成功记一条调试日志，含原始事件字段与合成后的值，
        方便下一轮真机排错（再出现 V 变 A 可直接看原始事件）。"""
        try:
            log(f"录入键位：{raw} -> {value!r}")
        except Exception:
            pass

    def _on_press(self, event):
        if self._capturing:
            name = _MOUSE_BUTTON_NAMES.get(event.num)
            if name is not None:
                self._log_capture(f"鼠标 button={event.num}", name)
                self._end_capture(name)
            return "break"
        # 未录入：准备进入录入态（真正进入在 ButtonRelease，
        # 这样点格子那一下本身不会被录入）
        self._arming = True
        return None

    def _on_release(self, event):
        if self._capturing:
            return None
        if self._arming:
            self._arming = False
            self._start_capture()
        return None

    def _on_wheel(self, event):
        if not self._capturing:
            return None  # 不录入时放行，让画布滚动
        name = "滚轮上" if event.delta > 0 else "滚轮下"
        self._log_capture(f"滚轮 delta={event.delta}", name)
        self._end_capture(name)
        return "break"

    def _on_key(self, event):
        if not self._capturing:
            return None  # 未录入态：正常打字
        ks = event.keysym
        kc = getattr(event, "keycode", 0) or 0
        if ks == "Escape" or kc == 0x1B:
            self._end_capture(None)
            return "break"
        if ks == "Delete" or kc == 0x2E:
            self._end_capture("")
            return "break"
        if ks in _MOD_KEYSYMS or kc in _VK_MODS:
            # 修饰键左右区分：keysym（Shift_L 等）或 VK 0xA0–0xA5，哪个有算哪个
            name = _MOD_KEYSYMS.get(ks) or _VK_NAMES.get(kc)
            if name is not None and name not in self._pending_mods:
                self._pending_mods.append(name)
            if self._mod_timer is None:
                self._mod_timer = self.after(300, self._finish_modifier_only)
            return "break"
        # v4.3：base 键名优先用 keycode（物理按键），查不到再回退 keysym
        # （keysym 随键盘布局变化会错，如 V 变 A）。
        base = self._keycode_to_name(kc) or self._keysym_to_name(ks)
        if base is None:
            return "break"  # 词表外的键：不录入，继续等（Esc 可取消）
        mods = self._compose_mods()
        full = "+".join(mods + [base]) if mods else base
        norm = normalize_key_value(full)
        self._log_capture(f"keysym={ks} keycode={kc} state={getattr(event, 'state', None)}", full)
        self._end_capture(norm if norm is not None else None)
        return "break"

    def _on_focus_out(self, event):
        if self._capturing:
            # 保险：焦点丢了（切到别的窗口）就取消录入，恢复旧值，避免 grab 卡住
            self._end_capture(None)


class CapsuleButton(tk.Canvas):
    """胶囊按钮（v4.2 修 9）：ttk.Button 是方角，Canvas 自绘圆角胶囊。
    状态 normal/hover/pressed/disabled；configure(state=...) 与 _set_busy 兼容。
    高 36px，宽按文字自适应（最少 96px）。"""
    def __init__(self, master, text, command=None, bg=BTN_BG, fg=TEXT,
                 border=BORDER, hover=HOVER, pressed=BTN_PRESSED,
                 font=FONT_BTN, height=36, min_width=88, **kw):
        self._text = text
        self._command = command
        self._bg = bg
        self._fg = fg
        self._border = border
        self._hover_bg = hover
        self._pressed_bg = pressed
        self._font = font
        self._height = height
        self._state = "normal"
        self._hovering = False
        self._pressing = False
        f = tkfont.Font(font=font)
        w = max(min_width, f.measure(text) + 24)
        super().__init__(master, width=w, height=height,
                         bg=BG, highlightthickness=0, bd=0, **kw)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)
        self._draw()

    @staticmethod
    def _capsule_points(x0, y0, x1, y1, r):
        import math
        pts = []
        for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0),
                           (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
            for i in range(7):
                a = math.radians(a0 + i * 15)
                pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        return pts

    def _draw(self):
        self.delete("all")
        w = int(self["width"])
        h = int(self["height"])
        if self._state == "disabled":
            fill, fg = BTN_DISABLED, MUTED
        elif self._pressing:
            fill, fg = self._pressed_bg, self._fg
        elif self._hovering:
            fill, fg = self._hover_bg, self._fg
        else:
            fill, fg = self._bg, self._fg
        pts = self._capsule_points(1, 1, w - 1, h - 1, h // 2)
        self.create_polygon(pts, fill=fill, outline=self._border,
                            smooth=True, width=1)
        self.create_text(w // 2, h // 2 + 1, text=self._text, fill=fg,
                         font=self._font)

    def _on_enter(self, event):
        if self._state == "disabled":
            return
        self._hovering = True
        if event.state & 0x100:  # 按住左键滑回按钮上：重新进入按下态
            self._pressing = True
        self._draw()

    def _on_leave(self, event):
        self._hovering = False
        self._pressing = False
        self._draw()

    def _on_press(self, event):
        if self._state == "disabled":
            return
        self._pressing = True
        self._draw()

    def _on_release(self, event):
        was_pressing = self._pressing
        self._pressing = False
        self._draw()
        if self._state != "disabled" and was_pressing and self._command:
            self._command()

    def set_state(self, state):
        self._state = "disabled" if state == "disabled" else "normal"
        if self._state == "disabled":
            self._hovering = False
            self._pressing = False
        self._draw()

    def configure(self, cnf=None, **kw):
        if "state" in kw:
            self.set_state(kw.pop("state"))
        if "command" in kw:
            self._command = kw.pop("command")
        if "text" in kw:
            self._text = kw.pop("text")
            self._draw()
        if kw or cnf:
            super().configure(cnf, **kw)

    config = configure

    def cget(self, key):
        if key == "state":
            return self._state
        return super().cget(key)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Valorant 设置助手 v4.8")
        self.geometry("960x640")  # v4.2：按钮从 5 个加到 8 个（预设×2 + 停止），900 宽装不下
        self.minsize(900, 600)
        self.configure(bg=BG)
        self._resolve_fonts()  # v4.2：Segoe UI 优先，无则回退（要在 _build 之前）
        self.store = ProfileStore()
        self.engine = AIEngine(self.store, self._on_log, self._on_status)
        self.current_tab = "控制"
        self.current_sub = ""
        self.widgets = {}   # item_id -> {"kind", "var"/"entry", "status_lbl"}
        self._busy = False  # 识别/套用/自测进行中：按钮禁用 + 状态轮询不覆盖操作状态
        self.action_btns = []  # 操作按钮（忙时禁用，防重复点；停止按钮不在里面）
        self._build()
        self._refresh_game_status()

    def _resolve_fonts(self):
        """v4.2：字体用 Segoe UI（Windows 自带），无 Segoe UI 时回退到
        Microsoft YaHei / TkDefaultFont。tk 已初始化后按实际可用 family 解析，
        改写 FONT_* 全局元组（_build 之前调用）。"""
        global FONT_TITLE, FONT_SECTION, FONT_TAB, FONT_BODY, FONT_META
        global FONT_BTN, FONT_BTN_PRIMARY
        try:
            fams = set(tkfont.families())
        except Exception:
            return
        if "Segoe UI" in fams:
            fam = "Segoe UI"
        elif "Microsoft YaHei" in fams:
            fam = "Microsoft YaHei"
        else:
            fam = "TkDefaultFont"
        FONT_TITLE = (fam, 20, "bold")
        FONT_SECTION = (fam, 12, "bold")
        FONT_TAB = (fam, 11)
        FONT_BODY = (fam, 10)
        FONT_META = (fam, 9)
        FONT_BTN = (fam, 10)
        FONT_BTN_PRIMARY = (fam, 11, "bold")

    def _style(self):
        st = ttk.Style(self)
        st.theme_use("clam")
        st.configure("TFrame", background=BG)
        # v4.2 毛玻璃卡片：略浅的深色底 + 很细的浅色描边（大圆角 tkinter 做不到，
        # 见 _build 注释；卡片用细边框 + 色块模拟玻璃感）
        st.configure("Card.TFrame", background=CARD, borderwidth=1,
                     relief="solid", bordercolor=BORDER)
        # 双槽位键位格的容器：卡片底、无边框（不与外层卡片描边叠加）
        st.configure("Cell.TFrame", background=CARD)
        st.configure("TLabel", background=BG, foreground=TEXT, font=FONT_BODY)
        st.configure("Title.TLabel", font=FONT_TITLE)
        st.configure("Muted.TLabel", foreground=MUTED, font=FONT_META)
        st.configure("Section.TLabel", background=CARD, foreground=TEXT,
                     font=FONT_SECTION)
        st.configure("Unknown.TLabel", background=CARD, foreground=MUTED,
                     font=FONT_META)
        # 已改态：琥珀色（待提交），不再用品牌红——红只做主按钮与出错态，
        # 否则“已改”会被读成“出错”（unslop：语义色只表意）
        st.configure("Edited.TLabel", background=CARD, foreground=WARN,
                     font=FONT_META)
        st.configure("Red.TButton", background=RED, foreground="#FFFFFF",
                     font=FONT_BTN_PRIMARY, borderwidth=0, padding=12)
        # apple-design §1：按下要有即时反馈——pressed 比 active 再深一档，
        # 不要只等松开才变色
        st.map("Red.TButton", background=[("pressed", RED_PRESSED),
                                          ("active", "#E03A48")])
        st.configure("Dark.TButton", background=BTN_BG, foreground=TEXT,
                     font=FONT_BTN, borderwidth=0, padding=8)
        st.map("Dark.TButton", background=[("pressed", BTN_PRESSED),
                                           ("active", HOVER)])
        st.configure("Tab.TButton", background=CARD, foreground=MUTED,
                     font=FONT_TAB, borderwidth=0, padding=12)
        st.map("Tab.TButton", background=[("pressed", CARD2), ("active", CARD2)],
               foreground=[("active", TEXT)])
        st.configure("TabSel.TButton", background=CARD2, foreground=TEXT,
                     font=FONT_TAB, borderwidth=0, padding=12)
        st.map("TabSel.TButton", background=[("pressed", CARD2), ("active", CARD2)])
        st.configure("SubTab.TButton", background=BG, foreground=MUTED,
                     font=FONT_BTN, borderwidth=0, padding=8)
        st.map("SubTab.TButton", background=[("pressed", CARD2), ("active", CARD2)],
               foreground=[("active", TEXT)])
        st.configure("SubTabSel.TButton", background=CARD2, foreground=TEXT,
                     font=FONT_BTN, borderwidth=0, padding=8)
        st.map("SubTabSel.TButton", background=[("pressed", CARD2), ("active", CARD2)])
        st.configure("TEntry", fieldbackground=ENTRY_BG, foreground=TEXT,
                     borderwidth=0, font=FONT_BODY)
        st.configure("TCombobox", fieldbackground=ENTRY_BG, foreground=TEXT,
                     borderwidth=0, font=FONT_BODY)
        # 下拉弹出列表默认走系统配色，在深色界面里会闪白；统一成深色
        self.option_add("*TCombobox*Listbox.background", ENTRY_BG)
        self.option_add("*TCombobox*Listbox.foreground", TEXT)
        self.option_add("*TCombobox*Listbox.selectBackground", RED)
        self.option_add("*TCombobox*Listbox.selectForeground", "#FFFFFF")

    def _build(self):
        self._style()
        top = ttk.Frame(self)
        top.pack(fill="x", padx=24, pady=12)
        ttk.Label(top, text="Valorant 设置助手 v4.2", style="Title.TLabel").pack(side="left")
        self.profile_lbl = ttk.Label(top, text="档案：默认", foreground=MUTED)
        self.profile_lbl.pack(side="left", padx=(16, 0))
        self.status_lbl = ttk.Label(top, text="● 检测游戏中…", foreground=MUTED)
        self.status_lbl.pack(side="right")
        sub = ttk.Label(self, text="识别游戏设置 → 在软件里改 → 一键套用到游戏；没识别上的项保持空白，绝不乱写",
                        style="Muted.TLabel")
        sub.pack(anchor="w", padx=24)
        # 细分隔线：顶栏与导航之间只用发丝线，不用色块（unslop：深度来自发丝线与表面台阶）
        tk.Frame(self, height=1, bg=HAIRLINE).pack(fill="x", padx=24, pady=(12, 0))
        # 主标签页（游戏内顺序）
        tabs = ttk.Frame(self)
        tabs.pack(fill="x", padx=24, pady=(12, 0))
        self.tabs_frame = tabs
        self.tab_btns = {}
        for t in TAB_ORDER:
            b = ttk.Button(tabs, text=t, style="Tab.TButton",
                           command=lambda t=t: self._switch_tab(t))
            b.pack(side="left", padx=4)
            self.tab_btns[t] = b
        # 选中标签下的红色指示条（此前选中的标签没有任何视觉区分，找不到“我在哪”）
        self.tab_ind_wrap = ttk.Frame(self, height=2)
        self.tab_ind_wrap.pack(fill="x", padx=24)
        self.tab_ind_wrap.pack_propagate(False)
        self.tab_indicator = tk.Frame(self.tab_ind_wrap, height=2, bg=RED)
        tabs.bind("<Configure>", lambda e: self._position_tab_indicator())
        # 子标签页（控制 / 画面有；其余为空）
        self.subs_frame = ttk.Frame(self)
        self.subs_frame.pack(fill="x", padx=24, pady=(8, 0))
        self.sub_btns = {}
        # 操作按钮：只有一个主按钮（套用到游戏，最终提交）；识别只是读取，
        # 不应与提交动作抢红色（unslop：一屏一个主动作，其余安静）
        # v4.2：全部胶囊化（CapsuleButton 自绘圆角）；主按钮红底白字，
        # 次按钮深色玻璃底 + 细描边 + 白字；停止按钮同次要样式，
        # 但不进 action_btns（忙时不禁用，正好在需要时能点）
        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=24, pady=16)
        self.action_btns = []
        actions = [
            ("识别当前设置", False, self._recognize),
            ("完整识别（枚举下拉）", False, lambda: self._recognize(full=True)),
            ("套用到游戏", True, self._apply),
            ("保存", False, self._save),
            ("保存预设…", False, self._save_preset),
            ("读取预设…", False, self._load_preset),
            ("识别自测", False, self._selftest),
        ]
        for i, (text, primary, cmd) in enumerate(actions):
            if primary:
                b = CapsuleButton(btns, text=text, command=cmd, bg=RED,
                                  fg="#FFFFFF", border=RED, hover="#E03A48",
                                  pressed=RED_PRESSED, font=FONT_BTN_PRIMARY)
            else:
                b = CapsuleButton(btns, text=text, command=cmd)
            b.pack(side="left", padx=(0, 6) if i < len(actions) - 1 else (0, 0))
            self.action_btns.append(b)
        # 停止按钮：修 3（F9 的界面入口）。不进 action_btns，否则识别进行中
        # 它会被 _set_busy 禁用，正好在需要时点不了。
        self.stop_btn = CapsuleButton(btns, text="停止 (F9)",
                                      command=self._stop_engine)
        self.stop_btn.pack(side="left", padx=(6, 0))
        # 编辑区（卡片 + 可滚动 Canvas；Bug 5 修复：self.canvas + _sync_scroll + 钳制）
        main = ttk.Frame(self)
        main.pack(fill="both", expand=True, padx=24)
        card = ttk.Frame(main, style="Card.TFrame")
        card.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(card, bg=CARD, highlightthickness=0)
        scroll = ttk.Scrollbar(card, orient="vertical", command=self.canvas.yview)
        self.inner = ttk.Frame(self.canvas, style="Card.TFrame")
        self.inner.bind("<Configure>", lambda e: self._sync_scroll())
        self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.canvas.configure(yscrollcommand=scroll.set)
        self.canvas.bind("<Configure>", lambda e: self._sync_scroll())
        self.canvas.bind_all("<MouseWheel>", self._on_wheel)
        self.canvas.pack(side="left", fill="both", expand=True, padx=8, pady=8)
        scroll.pack(side="right", fill="y")
        # 日志：不用 LabelFrame（clam 默认边框与标签颜色不在色阶里），
        # 改用发丝线 + 安静的文字标题 + 日志区本身
        log_frm = ttk.Frame(self)
        log_frm.pack(fill="x", padx=24, pady=(16, 16))
        tk.Frame(log_frm, height=1, bg=HAIRLINE).pack(fill="x", pady=(0, 8))
        ttk.Label(log_frm, text="运行日志", style="Muted.TLabel").pack(anchor="w")
        self.log_box = tk.Text(log_frm, height=6, state="disabled", bg=CARD,
                               fg=TEXT, font=FONT_LOG, borderwidth=0,
                               spacing1=2, spacing3=2)
        self.log_box.pack(fill="x", pady=(4, 0))
        # 日志按性质着色（apple-design §16：反馈分四种——状态/完成/警告/出错）；
        # 完成优先于出错，避免“套用完成：…失败 N 项”这类汇总行被染红
        self.log_box.tag_configure("log_err", foreground=RED)
        self.log_box.tag_configure("log_ok", foreground=GREEN)
        self._render_subtabs()
        self._render_tab()
        self._on_log(log("v4 已启动。点“识别当前设置”读游戏里的设置，改完点“套用到游戏”。"))

    # ---- 滚动修复（Bug 5）：统一同步 + 钳制，永不翻出空白页 ----
    def _sync_scroll(self):
        self.canvas.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        top, bottom = self.canvas.yview()
        bbox = self.canvas.bbox("all")
        # 视口高度：已映射时用 winfo_height；未映射（启动瞬间）回退到配置高度
        vp = max(self.canvas.winfo_height(), int(self.canvas.cget("height") or 0))
        if bbox is not None and (bbox[3] - bbox[1]) <= vp:
            # 内容比视口矮：视图必须回顶，否则停在旧偏移上就是空白页
            # （切标签时 _switch_tab 已 moveto(0)，这里兜底识别后重渲染/窗口缩放等路径）
            if top != 0.0:
                self.canvas.yview_moveto(0.0)
        elif bottom > 1.0:
            self.canvas.yview_moveto(max(0.0, 1.0 - (bottom - top)))

    def _on_wheel(self, event):
        self.canvas.yview_scroll(-1 * int(event.delta / 120), "units")
        self._sync_scroll()

    def _switch_tab(self, tab):
        self._collect()  # 切页前先收回当前页的编辑，别让已改的值丢了
        self.current_tab = tab
        self.current_sub = ""
        self._render_subtabs()
        self._render_tab()
        self.canvas.yview_moveto(0)  # 切页回顶
        self._sync_scroll()
        self._mark_selected_tabs()

    def _switch_sub(self, sub):
        self._collect()  # 同上：切子页前收回编辑
        self.current_sub = sub
        self._render_tab()
        self.canvas.yview_moveto(0)
        self._sync_scroll()
        self._mark_selected_tabs()

    def _mark_selected_tabs(self):
        """选中态：主标签用 TabSel 样式 + 红色指示条；子标签用 SubTabSel 样式。
        此前选中的标签没有任何视觉区分（找不到“我在哪”）。"""
        for t, b in self.tab_btns.items():
            b.configure(style="TabSel.TButton" if t == self.current_tab else "Tab.TButton")
        for s, b in self.sub_btns.items():
            b.configure(style="SubTabSel.TButton" if s == self.current_sub else "SubTab.TButton")
        self._position_tab_indicator()

    def _position_tab_indicator(self):
        """把红色指示条放到当前主标签正下方；窗口未映射时几何尺寸为 0，直接跳过，
        等 <Configure> 事件再定位。"""
        b = self.tab_btns.get(self.current_tab)
        if b is None:
            return
        try:
            self.update_idletasks()
            x = b.winfo_x()
            w = b.winfo_width()
        except Exception:
            return
        if w <= 1:
            return
        self.tab_indicator.place(x=x, y=0, width=w, height=2)

    def _render_subtabs(self):
        for w in self.subs_frame.winfo_children():
            w.destroy()
        self.sub_btns = {}
        subs = []
        if self.current_tab == "控制":
            subs = CONTROL_SUBTABS
        elif self.current_tab == "画面":
            subs = VIDEO_SUBTABS
        elif self.current_tab == "音频":
            subs = AUDIO_SUBTABS
        elif self.current_tab == "观战":
            subs = SPECTATE_SUBTABS  # v4.1：观战页 通用/控制 子标签按钮
        for s in subs:
            b = ttk.Button(self.subs_frame, text=s, style="SubTab.TButton",
                           command=lambda s=s: self._switch_sub(s))
            b.pack(side="left", padx=4)
            self.sub_btns[s] = b
        self._mark_selected_tabs()

    def _tab_items(self):
        """当前页要显示的项（按分区、顺序），含 ADS 镜像区。"""
        tab = self.current_tab
        out = []  # (section, item_id, def_tuple)
        if tab == "控制":
            sub = self.current_sub or CONTROL_SUBTABS[0]
            for d in SETTINGS_DEF:
                if d[1] == tab and d[2] == sub:
                    out.append((d[3], d[0], d))
        elif tab in ("画面", "音频", "观战"):
            subs = (VIDEO_SUBTABS if tab == "画面" else
                    AUDIO_SUBTABS if tab == "音频" else SPECTATE_SUBTABS)
            sub = self.current_sub or subs[0]
            for d in SETTINGS_DEF:
                if d[1] == tab and d[2] == sub:
                    out.append((d[3], d[0], d))
        elif tab == "准星":
            for d in SETTINGS_DEF:
                if d[1] == tab:
                    out.append((d[3], d[0], d))
            # ADS 镜像区：与主准星同名项，id 加 ADS: 前缀
            for d in SETTINGS_DEF:
                if d[0] in [f"C{i:02d}" for i in range(10, 41)]:
                    out.append(("瞄准（ADS）", "ADS:" + d[0], d))
        else:
            for d in SETTINGS_DEF:
                if d[1] == tab:
                    out.append((d[3], d[0], d))
        return out

    def _render_tab(self):
        for w in self.inner.winfo_children():
            w.destroy()
        self.widgets = {}
        row = 0
        last_section = None
        for section, item_id, d in self._tab_items():
            if section != last_section:
                ttk.Label(self.inner, text=section, style="Section.TLabel").grid(
                    row=row, column=0, columnspan=3, sticky="w", padx=8, pady=(12, 4))
                row += 1
                last_section = section
            self._add_row(item_id, d, row)
            row += 1
        self._sync_scroll()

    def _add_row(self, item_id, d, row):
        _, _, _, _, name_cn, _, kind = d
        base_id = item_id.split(":", 1)[-1]
        never_apply = base_id in NEVER_APPLY_IDS
        value, edited, conf = self.store.get(item_id)
        ttk.Label(self.inner, text=name_cn, background=CARD, foreground=TEXT).grid(
            row=row, column=0, sticky="w", padx=8, pady=4)
        if kind == "toggle":
            var = tk.StringVar(value=value if value is not None else "")
            frm = ttk.Frame(self.inner, style="Card.TFrame")
            frm.grid(row=row, column=1, sticky="w", padx=8, pady=4)
            btns = {}
            for opt in ("开", "关"):
                b = tk.Button(frm, text=opt, font=FONT_BTN,
                              bg=CARD2 if var.get() == opt else ENTRY_BG,
                              fg=TEXT if var.get() == opt else MUTED,
                              activebackground=HOVER, relief="flat", padx=12, pady=4,
                              command=lambda o=opt, v=var, iid=item_id: self._set_toggle_var(iid, v, o))
                b.pack(side="left", padx=4)
                btns[opt] = b
            self.widgets[item_id] = {"kind": kind, "var": var, "btns": btns}
        elif kind == "choice":
            var = tk.StringVar(value=value if value is not None else "")
            opts = OPTIONS.get(item_id.split(":", 1)[-1]) or []
            cb = ttk.Combobox(self.inner, textvariable=var, values=opts, width=20)
            if never_apply:
                # v4.1 硬规则：永不应用项只读显示，不许改（改显示模式会切全屏独占，
                # 工具将抓不到游戏画面）。
                cb.configure(state="disabled")
            cb.grid(row=row, column=1, sticky="w", padx=8, pady=4)
            self.widgets[item_id] = {"kind": kind, "var": var}
            if not never_apply:
                # 下拉改完立刻刷新本行状态（不用等保存）
                var.trace_add("write", lambda *a, iid=item_id: self._refresh_row_status(iid))
        elif kind in ("action", "mirror"):
            ttk.Label(self.inner, text="（游戏内操作，不参与识别）", style="Unknown.TLabel").grid(
                row=row, column=1, sticky="w", padx=8, pady=4)
            self.widgets[item_id] = {"kind": kind, "var": None}
        elif kind == "key":
            # v4.2 双槽位：主 + 副两个录入格（修 7）。值是“主|副”字符串；
            # 两个格子都用点按录入（修 6），录入完立刻入库并刷新本行状态（v4.3）。
            parts = str(value).split("|") if value is not None else ["", ""]
            while len(parts) < 2:
                parts.append("")
            frm = ttk.Frame(self.inner, style="Cell.TFrame")
            frm.grid(row=row, column=1, sticky="w", padx=8, pady=6)
            e = KeyCaptureEntry(frm, width=12,
                                on_capture=lambda v, iid=item_id: self._on_key_captured(iid))
            if parts[0]:
                e.insert(0, parts[0])
            e.pack(side="left", padx=(0, 4))
            e2 = KeyCaptureEntry(frm, width=12,
                                 on_capture=lambda v, iid=item_id: self._on_key_captured(iid))
            if parts[1]:
                e2.insert(0, parts[1])
            e2.pack(side="left")
            for ee in (e, e2):
                ee.bind("<FocusOut>", lambda ev, iid=item_id: self._refresh_row_status(iid))
            self.widgets[item_id] = {"kind": kind, "entry": e, "entry2": e2}
        else:
            e = ttk.Entry(self.inner, width=22)
            if value is not None:
                e.insert(0, str(value))
            e.grid(row=row, column=1, sticky="w", padx=8, pady=4)
            # 输入框失去焦点时刷新本行状态（不用等保存）
            e.bind("<FocusOut>", lambda ev, iid=item_id: self._refresh_row_status(iid))
            self.widgets[item_id] = {"kind": kind, "entry": e}
        # 状态列：永不应用项显示“永不应用”；未知=灰字“未识别”，已改=琥珀点
        if never_apply:
            st = ttk.Label(self.inner, text="永不应用", style="Unknown.TLabel")
        elif value is None:
            st = ttk.Label(self.inner, text="未识别", style="Unknown.TLabel")
        elif edited:
            st = ttk.Label(self.inner, text="● 已改", style="Edited.TLabel")
        else:
            st = ttk.Label(self.inner, text="", style="Unknown.TLabel")
        st.grid(row=row, column=2, sticky="w", padx=8, pady=4)
        self.widgets[item_id]["status_lbl"] = st
        # 同类行同高（unslop：列表行一个高度、一个间距）
        self.inner.grid_rowconfigure(row, minsize=ROW_MIN_H)

    def _set_toggle_var(self, item_id, var, opt):
        """开关点按：只就地刷新两个按钮和本行状态，不重建整页。
        v4 旧逻辑是 set 后立刻 _render_tab()，重建时 var 按存档值重建，
        点按当场就被还原（86 个开关项都改不动）；且整页重建会吃掉按下反馈、
        丢焦点、滚回顶部附近。改动仍只进 var，真正入库还是 _collect()（保存/套用时）。"""
        var.set(opt)
        w = self.widgets.get(item_id)
        if not w:
            return
        for o, b in w.get("btns", {}).items():
            sel = (o == opt)
            b.configure(bg=CARD2 if sel else ENTRY_BG,
                        fg=TEXT if sel else MUTED)
        self._refresh_row_status(item_id)

    def _widget_value(self, w):
        """读一行界面上的当前值（不碰存档）。"""
        kind = w["kind"]
        if kind in ("action", "mirror"):
            return None
        if kind in ("toggle", "choice"):
            return w["var"].get().strip()
        if kind == "key":
            # v4.2 双槽位：主|副；副为空只写主；两格都空返回 ""（未绑定）。
            # 录入态的格子读旧值（不把“按下按键…”当成键位）。
            e, e2 = w["entry"], w.get("entry2")
            main = e.stored_value().strip() if hasattr(e, "stored_value") else e.get().strip()
            sub = ""
            if e2 is not None:
                sub = e2.stored_value().strip() if hasattr(e2, "stored_value") else e2.get().strip()
            return main + "|" + sub if sub else main
        return w["entry"].get().strip()

    def _on_key_captured(self, item_id):
        """v4.3：录入完成立即入库——读该行双格合成值（主|副，两格都空就是 ""），
        立刻 mark_edited，再刷新本行状态。旧逻辑只刷新状态列、从不入库，
        值全靠切页/保存/套用时的 _collect 才收，Del 清空很容易在收集中途丢掉，
        切页重建后旧值就“复活”了。注：_end_capture 里先设 _capturing=False
        再插新值、最后才调 on_capture，所以回调里 _widget_value 读到的是新值；
        录入态的格子 stored_value() 读旧值，收集中途的录入不会被误收。
        两格都空且存档从未有值时不入库（未知项保持未知，见 _collect 同款规则）。"""
        w = self.widgets.get(item_id)
        if not w:
            return
        val = self._widget_value(w)
        if val is None:
            return
        if val == "":
            old_val, _, _ = self.store.get(item_id)
            if old_val is None:
                self._refresh_row_status(item_id)
                return
        self.store.mark_edited(item_id, val)
        self._refresh_row_status(item_id)

    def _refresh_row_status(self, item_id):
        """按界面值与存档值对比，刷新一行的状态列（不重建整页）。"""
        w = self.widgets.get(item_id)
        if not w or "status_lbl" not in w:
            return
        if item_id.split(":", 1)[-1] in NEVER_APPLY_IDS:
            return  # 永不应用项的状态列固定不变
        value, edited, _ = self.store.get(item_id)
        cur = self._widget_value(w)
        lbl = w["status_lbl"]
        if cur in (None, "") and value is None:
            lbl.configure(text="未识别", style="Unknown.TLabel")
        elif cur != value or edited:
            lbl.configure(text="● 已改", style="Edited.TLabel")
        else:
            lbl.configure(text="", style="Unknown.TLabel")

    def _collect(self):
        """把界面值收回 store：只有用户改过的值才标 edited；空白保持未知。
        键位行读双值（主|副），经 _widget_value 拼好。"""
        for item_id, w in self.widgets.items():
            # v4.1 硬规则：永不应用项（V01 显示模式）不收编辑值，识别到的值只读显示。
            if item_id.split(":", 1)[-1] in NEVER_APPLY_IDS:
                continue
            kind = w["kind"]
            if kind in ("action", "mirror"):
                continue
            val = self._widget_value(w)
            if val is None:
                continue
            old_val, old_edited, _ = self.store.get(item_id)
            if val == "":
                if old_val is not None:
                    # 用户清空了一个已有值 = 显式解绑/清空，记为已改空值。
                    # v4.3：去掉 not old_edited 条件——旧条件让 Del 清空一个已改过
                    # 的值时被悄悄丢弃，切页重建后旧值“复活”。已是空值时重复记一次无害。
                    # 从未有值的未知项（old_val is None）仍跳过，保持“空白保持未知”。
                    self.store.mark_edited(item_id, "")
                continue
            if val != old_val:
                self.store.mark_edited(item_id, val)

    def _on_log(self, line):
        def _append():
            self.log_box.configure(state="normal")
            # 完成行优先：汇总行“套用完成：…失败 N 项”含“失败”二字，不能先判出错
            if "完成" in line:
                tag = "log_ok"
            elif any(k in line for k in ("失败", "出错", "错误", "未完成")):
                tag = "log_err"
            else:
                tag = None
            if tag:
                self.log_box.insert("end", line + "\n", tag)
            else:
                self.log_box.insert("end", line + "\n")
            # 只保留最近 500 行，避免长识别过程无限增长
            try:
                nlines = int(self.log_box.index("end-1c").split(".")[0])
                if nlines > 500:
                    self.log_box.delete("1.0", "%d.0" % (nlines - 500))
            except Exception:
                pass
            self.log_box.see("end")
            self.log_box.configure(state="disabled")
        self.after(0, _append)

    def _on_status(self, msg):
        def _set():
            self.status_lbl.configure(text="● " + msg)
        self.after(0, _set)

    def _set_busy(self, busy):
        """操作进行中：禁用操作按钮（防重复点开两个识别线程），
        并让状态轮询不再覆盖“正在识别/套用…”的操作状态。
        停止按钮不在 action_btns 里，忙时仍可点。"""
        self._busy = busy
        state = "disabled" if busy else "normal"
        for b in self.action_btns:
            try:
                b.configure(state=state)
            except Exception:
                pass

    def _refresh_game_status(self):
        def check():
            try:
                found = self.engine.driver.find_game_processes()
                ok = bool(found)
                text = ("● 游戏运行中：" + "/".join(f.replace(".exe", "") for f in found)
                        if ok else "● 未检测到游戏")
                fg = GREEN if ok else RED
            except Exception:
                text, fg = "● 仅 Windows 可操作游戏", MUTED
            # 忙时不覆盖操作状态（此前“正在识别…”最多 5 秒就被轮询刷掉）
            if not self._busy:
                self.after(0, lambda: self.status_lbl.configure(text=text, foreground=fg))
        threading.Thread(target=check, daemon=True).start()
        self.after(5000, self._refresh_game_status)

    def _save(self):
        self._collect()
        self.store.save()
        messagebox.showinfo("已保存", "方案已保存（只有已识别/已改过的项会被保存）。")

    def _stop_engine(self):
        """停止按钮（修 3）：与 F9 同效，调 engine.stop() 并更新状态。
        按钮不在 action_btns 里，识别/套用进行中仍可点。"""
        self.engine.stop()
        self._on_status("已停止（F9 / 停止按钮）")

    def _save_preset(self):
        """保存预设…（修 8）：把当前 store 内容按现有 JSON 格式原样写到
        用户选的 .json 文件。只写预设文件，不动 我的设置.json。"""
        self._collect()
        fn = filedialog.asksaveasfilename(
            title="保存预设",
            defaultextension=".json",
            initialfile=time.strftime("预设-%Y%m%d-%H%M.json"),
            filetypes=[("JSON 预设", "*.json"), ("全部文件", "*.*")])
        if not fn:
            return
        try:
            with open(fn, "w", encoding="utf-8") as f:
                json.dump(self.store.data, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("已保存", f"预设已保存到：\n{fn}")
        except Exception as e:
            messagebox.showerror("保存失败", f"写预设文件失败：{e}")

    def _load_preset(self):
        """读取预设…（修 8）：选 .json，先按 store.load() 的同一标准校验结构
        （version == VERSION 且含 agent_profiles），再确认框问用户，
        确认后载入内存并 _render_tab() 刷新。只换内存里的方案，
        不自动写 我的设置.json（要点“保存”才会落盘）。"""
        fn = filedialog.askopenfilename(
            title="读取预设",
            filetypes=[("JSON 预设", "*.json"), ("全部文件", "*.*")])
        if not fn:
            return
        try:
            with open(fn, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            messagebox.showerror("读取失败", f"预设文件不是合法 JSON：{e}")
            return
        if not (isinstance(data, dict) and data.get("version") == VERSION
                and isinstance(data.get("agent_profiles"), dict)):
            messagebox.showerror("读取失败",
                                 "这不是本软件的预设文件（须含 version 与 agent_profiles）。")
            return
        if not messagebox.askyesno("确认读取",
                                   "将替换当前方案（未保存的改动会丢失）。\n确定读取这个预设吗？"):
            return
        self.store.data = data
        self._render_tab()
        messagebox.showinfo("已读取", f"已读取预设：\n{fn}")

    def _ask_launch(self):
        return messagebox.askyesno("游戏未运行", "没检测到无畏契约进程。\n要现在启动游戏吗？")

    def _recognize(self, full=False):
        def run():
            self.after(0, lambda: self._set_busy(True))
            try:
                self._on_status("正在识别…")
                self.engine.full_dropdowns = full
                try:
                    rep = self.engine.recognize_all(ask_launch=self._ask_launch)
                except (GameNotRunningError, SettingsOpenError) as e:
                    self.after(0, lambda: messagebox.showwarning("识别未完成", str(e)))
                    self._on_status("识别未完成")
                    return
                self.after(0, self._after_recognize, rep)
            finally:
                self.after(0, lambda: self._set_busy(False))
        threading.Thread(target=run, daemon=True).start()

    def _after_recognize(self, rep):
        self.profile_lbl.configure(text="档案：" + rep.get("profile", "默认"))
        self._render_tab()
        msg = (f"识别完成：{rep['found']} 项。\n"
               f"未找到 {len(rep['missing'])} 项，前置未开 {len(rep['blocked'])} 项。\n"
               f"耗时：{rep.get('timings', '')}")
        if rep["missing"]:
            msg += "\n未找到：" + "、".join(
                BY_ID[i][4] if i in BY_ID else i for i in rep["missing"][:10])
        messagebox.showinfo("识别完成", msg)

    def _apply(self):
        def run():
            self.after(0, lambda: self._set_busy(True))
            try:
                self._on_status("正在套用…")
                self._collect()
                self.store.save()
                try:
                    rep = self.engine.apply_all(ask_launch=self._ask_launch)
                except (GameNotRunningError, SettingsOpenError) as e:
                    self.after(0, lambda: messagebox.showwarning("套用未完成", str(e)))
                    self._on_status("套用未完成")
                    return
                self.after(0, lambda: messagebox.showinfo(
                    "套用完成",
                    f"改了 {rep['applied']} 项；跳过 {len(rep['skipped'])} 项；"
                    f"失败 {len(rep['failed'])} 项。\n耗时：{rep.get('timings', '')}"))
                self._on_status("套用完成")
            finally:
                self.after(0, lambda: self._set_busy(False))
        threading.Thread(target=run, daemon=True).start()

    def _selftest(self):
        import glob
        shots_dir = os.path.join(APP_DIR, "test-shots")
        files = sorted(glob.glob(os.path.join(shots_dir, "*.png")))
        if not files:
            messagebox.showinfo("识别自测", "test-shots 目录下没有截图。")
            return

        def run():
            self.after(0, lambda: self._set_busy(True))
            try:
                self._on_status("正在自测…")
                per_file, summary = selftest_on_images(files)
                lines = [f"{p['file']}：识别到 {p['found']} 项" for p in per_file]
                if summary["rate"] is not None:
                    lines.append(f"准确率：{summary['rate'] * 100:.1f}% "
                                 f"（对 {summary['right']} / 错 {summary['wrong']} / "
                                 f"漏 {summary['missed']}）")
                self.after(0, lambda: messagebox.showinfo("识别自测", "\n".join(lines)))
                self._on_status("自测完成")
            finally:
                self.after(0, lambda: self._set_busy(False))
        threading.Thread(target=run, daemon=True).start()

    def on_close(self):
        try:
            self.engine.stop()
        except Exception:
            pass
        self.destroy()


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", nargs="?", const="test-shots", default=None,
                    help="离线识别测试：对目录下 PNG 跑识别管线并打印报告")
    ap.add_argument("--ui-smoke", action="store_true",
                    help="界面冒烟测试：建窗口后退出（headless 用）")
    args = ap.parse_args()
    if args.selftest is not None:
        import glob
        d = args.selftest
        if not os.path.isabs(d):
            d = os.path.join(APP_DIR, d)
        files = sorted(glob.glob(os.path.join(d, "*.png")))
        truth = {}
        for f in files:
            tj = os.path.splitext(f)[0] + ".truth.json"
            if os.path.exists(tj):
                with open(tj, encoding="utf-8") as fh:
                    truth[os.path.basename(f)] = json.load(fh)
        per_file, summary = selftest_on_images(files, truth or None)
        for p in per_file:
            print(f"{p['file']}: found={p['found']}", end="")
            if "rate" in p or "right" in p:
                print(f" right={p.get('right')} wrong={p.get('wrong')} "
                      f"missed={p.get('missed')}", end="")
                for item_id, kind, want, got in p.get("details", []):
                    name = BY_ID.get(item_id, (item_id,))[0] if False else item_id
                    print(f"\n  [{kind}] {name}: want={want} got={got}", end="")
            if p["unmatched"]:
                print(f" | 未识别行: {p['unmatched'][:5]}", end="")
            print()
        print("SUMMARY:", summary)
        return
    if args.ui_smoke:
        app = App()
        app.update_idletasks()
        app.update()
        print("UI smoke OK: tabs=", len(app.tab_btns), "rows=", len(app.widgets))
        app.destroy()
        return
    if sys.platform != "win32":
        print("这个软件是给 Windows 用的，请在 Windows 电脑上运行。")
        print("离线识别测试可用：python main.py --selftest test-shots")
        return
    app = App()
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()


if __name__ == "__main__":
    main()
