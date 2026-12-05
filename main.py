"""
无畏契约 AI 设置助手 v4
========================
v3.1 重做版。相对 v3.1 的全部改动见 v4-audit.md；要点：
  - 设置项 84 -> 298（通用 33、控制 82、准星 45、视频 55、音频 32、观战 51），名称与游戏内逐字核对
    （v4.1 按用户 40 张国服实拍逐字校对：改名 100+ 处、新增 66 项、删 C23/C34）
  - 默认空白：没有任何默认值；没识别上、没改过的项，应用时一律不碰、不写
  - 三态档案：每项只有 已识别 / 已修改 / 未知 三种状态；未知项在界面显示空白 +“未识别”
  - 特工档案：键位按档案分桶存储，应用时先切档案再套用，绝不跨档案
  - 识别：预处理两档、多轮投票、字典约束匹配、按类型解析值、系统翻页到底（画面哈希判定）
  - 应用：滑条“输入数字优先、拖动兜底、回读校验、重试微调”；下拉点开枚举选项；开关亮度判定选中态
  - 游戏检测：进程在就直接应用；打不开设置界面时报“请打开设置界面”，不再误报“打开游戏”
  - 界面 1:1 还原游戏内设置：6 标签页、子标签、分区、顺序、配色 #0F1923/#FF4655/#ECE8E1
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

# ---------------- 配色（游戏内设置界面 1:1） ----------------
BG = "#0F1923"        # 游戏设置底色
CARD = "#1A242E"      # 行底色
CARD2 = "#212D39"     # 选中/高亮行
RED = "#FF4655"       # 品牌红（选中态、强调）
TEXT = "#ECE8E1"      # 主文字
MUTED = "#8B9BA8"     # 次要文字
GREEN = "#3DDC84"
WARN = "#FFC857"
ENTRY_BG = "#111C26"
BTN_BG = "#2A3742"
# --- 界面改版 token（ui-redesign）：只新增，不改上面 1:1 游戏配色 ---
# unslop：一条中性色阶 + 一个强调色；金色在 v4 界面里不存在，强调色是游戏品牌红 #FF4655，
# 按 unslop“保留真实品牌色”规则继续做唯一强调色；语义色只表意（绿=运行中，琥珀=待提交，红=出错）。
HAIRLINE = "#232E3A"      # 细分隔线：主文字 8% 叠在底色上的近似值，同色阶内
HOVER = "#3A4A5A"         # 悬停一步：原先散落在三处字面量，收拢为常量
RED_PRESSED = "#C93340"   # 主按钮按下态：比 RED 深一档（按下即时反馈）
BTN_PRESSED = "#232F3A"   # 次按钮按下态：比 BTN_BG 深一档
ROW_MIN_H = 36            # 列表行统一最小高度（unslop：同类行同高，默认行 36）
# 字体系统（CJK：Microsoft YaHei 是系统中文 family，有真实字重；标题 700 在中文里是正常标题字重）
FONT_TITLE = ("Microsoft YaHei", 18, "bold")
FONT_SECTION = ("Microsoft YaHei", 11, "bold")
FONT_TAB = ("Microsoft YaHei", 11)
FONT_BODY = ("Microsoft YaHei", 10)
FONT_META = ("Microsoft YaHei", 9)
FONT_BTN = ("Microsoft YaHei", 10)
FONT_BTN_PRIMARY = ("Microsoft YaHei", 11, "bold")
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


def parse_row_value(item_id, kind, row_words, name_end_x, pil_img=None):
    """解析一行里名字右侧的值。返回 (value, conf, detail)。
    value=None 表示该行解析失败（不是“未绑定”）；未绑定返回 ("", conf)。"""
    right = [w for w in row_words if w["x"] > name_end_x + 10]
    if kind == "key":
        if not right:
            return "", 0.9, "空值格=未绑定"
        v = normalize_key_value(right[0]["text"])
        if v is None:
            return None, 0.0, "键位值不在词表: " + right[0]["text"]
        # 副绑定在更右一格（取第 1 列主绑定）
        return v, right[0]["conf"], "主绑定"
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
                return m.group(0), w["conf"], "数字"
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
                    return m2.group(0), w["conf"], "数字（I/l/O 易混修正）"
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
        pyautogui.moveTo(x if x is not None else w // 2,
                         y if y is not None else h // 2)
        pyautogui.scroll(amount)

    def scroll_page(self, direction=-1, overlap_rows=5):
        """滚大约一屏：刻度数 = 屏高 ÷ 行高 − 重叠行。
        行高按 1080p 下 ROW_H=34px 随屏高缩放，故一屏的刻度数与分辨率无关
        （1080/34 ≈ 31 刻度，减 5 行重叠后约 26 刻度/步）。
        相邻截图重叠 overlap_rows 行（> 1 行高），不漏行；direction -1 往下、+1 往上。
        v4.1：原来每步只 scroll(-5)（约 5 行，不到一屏的四分之一），
        翻一页要十几步、每步还被 pyautogui PAUSE 拖 0.2 秒，识别翻页极慢。"""
        pyautogui, _, _ = self._import_gui()
        _, h = pyautogui.size()
        row_h = ROW_H * h / 1080.0
        clicks = max(3, int(h / row_h) - overlap_rows)
        self.scroll(direction * clicks)

    def click(self, x, y, button="left"):
        pyautogui, _, _ = self._import_gui()
        pyautogui.click(x, y, button=button)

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
    small = pil_img.convert("L").resize((64, 36))
    return hashlib.md5(small.tobytes()).hexdigest()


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
                if k not in found or v["conf"] > found[k]["conf"]:
                    found[k] = v
            needs_zoom.update(zoom2)
            rows = rows2 if len(rows2) > len(rows) else rows
        # 第三档：值区放大重读——单字值（1、A、D）整屏 OCR 常漏；
        # 把该行的值区裁出来 3 倍放大再读。
        for item_id, (row_words, name_end_x) in list(needs_zoom.items()):
            if item_id in found:
                f0 = found[item_id]
                if f0["conf"] >= 0.9 and "估算" not in f0.get("detail", "") \
                        and "兜底" not in f0.get("detail", "") and f0.get("value") != "":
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
            zrow = sorted(list(row_words) + zwords, key=lambda w: w["x"])
            val, conf, detail = parse_row_value(item_id, BY_ID[item_id][6], zrow, name_end_x, img)
            if val is None:
                continue
            if item_id not in found or conf > found[item_id]["conf"] \
                    or "估算" in found[item_id].get("detail", "") \
                    or "兜底" in found[item_id].get("detail", "") \
                    or found[item_id].get("value") == "":
                cy = sum(w["y"] + w["h"] // 2 for w in row_words) / len(row_words)
                right = [w for w in zrow if w["x"] > name_end_x + 10]
                if right:
                    vw = right[0]
                    vx, vy = vw["x"] + vw["w"] // 2, vw["y"] + vw["h"] // 2
                else:
                    vx, vy = int(name_end_x + _sx(img.size[0], 60)), int(cy)
                found[item_id] = {"value": val, "conf": float(conf),
                                  "x": int(name_end_x + _sx(img.size[0], 60)), "y": int(cy),
                                  "vx": vx, "vy": vy, "detail": detail + "（值区放大重读）"}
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
            cy = sum(w["y"] + w["h"] // 2 for w in row) / len(row)
            # 值格中心（应用时点这里）：取名字右侧第一个词的中心
            right = [w for w in row if w["x"] > name_end_x + 10]
            if right:
                vw = right[0]
                vx, vy = vw["x"] + vw["w"] // 2, vw["y"] + vw["h"] // 2
            else:
                vx, vy = int(name_end_x + _sx(pil_img.size[0], 60)), int(cy)
            found[item_id] = {"value": val, "conf": float(conf),
                              "x": int(name_end_x + _sx(pil_img.size[0], 60)), "y": int(cy),
                              "vx": vx, "vy": vy, "detail": detail}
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
        tabs = ["通用", "控制", "准星", "视频", "音频", "观战"]
        return sum(1 for t in tabs if t in text)

    def open_settings(self):
        """打开设置并验证确实打开了。验证失败报“请手动打开设置界面”，绝不报“打开游戏”。"""
        img = self.driver.screenshot()
        if self._settings_tabs_visible(img) >= 2:
            return True
        self.driver.focus_game()
        self.driver.press("esc")
        time.sleep(1.2)
        img = self.driver.screenshot()
        if self._settings_tabs_visible(img) >= 2:
            return True
        # 主菜单：点“设置”文字
        if self._click_text_on(img, "设置"):
            time.sleep(1.0)
            img = self.driver.screenshot()
            if self._settings_tabs_visible(img) >= 2:
                self._log("已打开设置。")
                return True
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
        """一屏一屏往下翻，每屏截图；滚后画面哈希不变 = 已到底，立即停。
        每屏等 0.3 秒让内容稳定。返回截图列表（不含重复的底屏）。
        v4.1：每步滚一屏（scroll_page，约 26 刻度，留 5 行重叠不漏行），
        步数上限 60 -> 20（一屏约 31 行，20 步可覆盖 600+ 行，远超单页长度）。"""
        self.driver.scroll_page(+1)
        time.sleep(0.3)
        self.driver.scroll_page(+1)
        time.sleep(0.3)
        shots = []
        prev_hash = None
        for i in range(20):
            if self._stop:
                break
            img = self.driver.screenshot()
            h = screen_hash(img)
            if prev_hash is not None and h == prev_hash:
                self._log(f"第 {i + 1} 屏与上一屏相同，已翻到底，共 {len(shots)} 屏。")
                break
            shots.append(img)
            prev_hash = h
            self._status(f"正在翻页：第 {len(shots)} 屏…")
            self.driver.scroll_page(-1)
            time.sleep(0.3)
        return shots

    def recognize_images(self, images, want_ids):
        """批量识别一组截图（并行 OCR + 放大二档补扫）。返回 (found, unmatched)。"""
        import numpy as np
        arrays = [np.array(im) for im in images]
        self.timer.start("OCR")
        all_words = self._ocr.ocr_batch(arrays)
        self.timer.stop()
        self._last_words = list(zip(images, all_words))  # 供 ADS 镜像区复用，不重复 OCR
        found = {}
        unmatched = []
        remaining = list(want_ids)
        for img, words in zip(images, all_words):
            words = [w for w in words if w["conf"] >= 0.35]
            f, _ = self._match_words(img, words, remaining)
            found.update(f)
            remaining = [i for i in remaining if i not in found]
            for row in cluster_rows(words, img.size[1]):
                line = "".join(w["text"] for w in row)
                if line.strip() and len(_norm_text(line)) >= 2 and match_name(line) is None:
                    if not any(k in line for k in ("设置", "关闭", "重置", "应用", "还原")):
                        unmatched.append(line)
            if not remaining:
                break
        # 第二档：放大重跑仍缺的项
        if remaining:
            big_arrays = [np.array(enhance_image(im)) for im in images]
            words2_all = self._ocr.ocr_batch(big_arrays)
            for img, words2 in zip(images, words2_all):
                for w in words2:
                    w["x"] //= 2; w["y"] //= 2; w["w"] //= 2; w["h"] //= 2
                words2 = [w for w in words2 if w["conf"] >= 0.35]
                f, _ = self._match_words(img, words2, remaining)
                found.update(f)
                remaining = [i for i in remaining if i not in found]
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
            ("视频", VIDEO_SUBTABS),
            ("音频", AUDIO_SUBTABS),
            ("观战", SPECTATE_SUBTABS),  # v4.1：观战 通用/控制 分开跑（K59+ 项在控制子页）
        ]
        # 跨子页累积的已识别值：ADS 镜像判定要 C05（通用子页）+ C09（开镜瞄准子页）两个值，
        # 单遍的 found 凑不齐，必须跨遍累积。
        found_all = {}
        report = {"profile": profile_name, "found": 0, "missing": [],
                  "blocked": [], "unmatched": [], "dropdown_options": {}}
        for main_tab, subs in plan:
            if self._stop:
                break
            for sub in subs:
                if self._stop:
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
            return normalize_key_value(str(cur)) == normalize_key_value(str(want))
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

    def _reread_row(self, item_id, y_hint):
        """重读某一行当前值：裁 y 附近 ±1 行高的带子 OCR（小图，快）。带宽随分辨率缩放。"""
        try:
            img = self.driver.screenshot()
            w, h = img.size
            y0 = max(0, int(y_hint) - _sy(h, 34))
            y1 = min(h, int(y_hint) + _sy(h, 35))
            crop = img.crop((0, y0, w, y1))
            import numpy as np
            words = [x for x in self._ocr.ocr_image(np.array(crop)) if x["conf"] >= 0.35]
            for x in words:
                x["y"] += y0
            f, _ = self._match_words(img, words, [item_id])
            if item_id in f:
                return f[item_id]["value"], f[item_id]
            return None, None
        except Exception:
            return None, None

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
            got, _ = self._reread_row(item_id, info["vy"])
            if got is not None:
                try:
                    if abs(float(str(got).replace(",", "")) - target) <= eps:
                        return True, got
                except ValueError:
                    pass
            self._log(f"滑条 [{item_id}] 第 {attempt + 1} 次未吻合（目标 {want}，读到 {got}），重试。")
        return False, got if 'got' in dir() else None

    def _set_key(self, item_id, want, info):
        self.driver.click(info["vx"], info["vy"])
        time.sleep(0.4)
        want_n = normalize_key_value(str(want))
        if want_n is None:
            return False, None
        if want_n == "":
            # 解绑：点开格子后按 Delete（游戏内解绑键；若无反应则按 Esc 取消）
            self.driver.press("delete")
            time.sleep(0.4)
        else:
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
        got, _ = self._reread_row(item_id, info["vy"])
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
                    got, _ = self._reread_row(item_id, info["vy"])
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
                    got, _ = self._reread_row(item_id, info["vy"])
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
            got, _ = self._reread_row(item_id, info["vy"])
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
            got, _ = self._reread_row(item_id, info["vy"])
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
        self.ensure_game_running(ask_launch)
        self.open_settings()
        profiles = [p for p in self.store.profile_names() if self.store.items(p)]
        report = {"applied": 0, "skipped": [], "failed": [], "timings": ""}
        if not profiles:
            self._log("没有已识别的设置可套用（档案全是空白）。先点“识别当前设置”。")
            return report
        for profile_name in profiles:
            if self._stop:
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
                if self._stop:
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
        time.sleep(0.3)
        self.driver.scroll_page(+1)
        time.sleep(0.3)
        prev_hash = None
        for _ in range(20):
            if self._stop or not pending:
                break
            img = self.driver.screenshot()
            h = screen_hash(img)
            if prev_hash is not None and h == prev_hash:
                break
            prev_hash = h
            self.timer.start("应用-扫描")
            found, _ = self.read_screen_image(img, [i for i in pending])
            self.timer.stop()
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
                status, detail = self._apply_one(item_id, want, info, known)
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
                time.sleep(0.3)
        # 第二遍：回顶重扫仍未找到的
        if pending:
            self._log(f"{tab}/{sub or '全部'} 第二遍重扫剩余 {len(pending)} 项。")
            self.driver.scroll_page(+1)
            time.sleep(0.3)
            self.driver.scroll_page(+1)
            time.sleep(0.3)
            prev_hash = None
            for _ in range(20):
                if self._stop or not pending:
                    break
                img = self.driver.screenshot()
                h = screen_hash(img)
                if prev_hash is not None and h == prev_hash:
                    break
                prev_hash = h
                found, _ = self.read_screen_image(img, [i for i in pending])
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
                    time.sleep(0.3)
        for item_id in list(pending):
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
from tkinter import ttk, messagebox


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Valorant 设置助手 v4")
        self.geometry("900x640")
        self.minsize(840, 600)
        self.configure(bg=BG)
        self.store = ProfileStore()
        self.engine = AIEngine(self.store, self._on_log, self._on_status)
        self.current_tab = "控制"
        self.current_sub = ""
        self.widgets = {}   # item_id -> {"kind", "var"/"entry", "status_lbl"}
        self._busy = False  # 识别/套用/自测进行中：按钮禁用 + 状态轮询不覆盖操作状态
        self.action_btns = []  # 5 个操作按钮（忙时禁用，防重复点）
        self._build()
        self._refresh_game_status()

    def _style(self):
        st = ttk.Style(self)
        st.theme_use("clam")
        st.configure("TFrame", background=BG)
        st.configure("Card.TFrame", background=CARD)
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
        ttk.Label(top, text="Valorant 设置助手 v4", style="Title.TLabel").pack(side="left")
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
        # 子标签页（控制 / 视频有；其余为空）
        self.subs_frame = ttk.Frame(self)
        self.subs_frame.pack(fill="x", padx=24, pady=(8, 0))
        self.sub_btns = {}
        # 操作按钮：只有一个主按钮（套用到游戏，最终提交）；识别只是读取，
        # 不应与提交动作抢红色（unslop：一屏一个主动作，其余安静）
        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=24, pady=16)
        self.action_btns = []
        actions = [
            ("识别当前设置", "Dark.TButton", self._recognize),
            ("完整识别（枚举下拉）", "Dark.TButton", lambda: self._recognize(full=True)),
            ("套用到游戏", "Red.TButton", self._apply),
            ("保存", "Dark.TButton", self._save),
            ("识别自测", "Dark.TButton", self._selftest),
        ]
        for i, (text, style, cmd) in enumerate(actions):
            b = ttk.Button(btns, text=text, style=style, command=cmd)
            b.pack(side="left", padx=(0, 8) if i < len(actions) - 1 else (0, 0))
            self.action_btns.append(b)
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
        elif self.current_tab == "视频":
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
        elif tab in ("视频", "音频", "观战"):
            subs = (VIDEO_SUBTABS if tab == "视频" else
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
        return w["entry"].get().strip()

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
        """把界面值收回 store：只有用户改过的值才标 edited；空白保持未知。"""
        for item_id, w in self.widgets.items():
            # v4.1 硬规则：永不应用项（V01 显示模式）不收编辑值，识别到的值只读显示。
            if item_id.split(":", 1)[-1] in NEVER_APPLY_IDS:
                continue
            kind = w["kind"]
            if kind in ("action", "mirror"):
                continue
            if kind == "toggle":
                val = w["var"].get().strip()
            elif kind == "choice":
                val = w["var"].get().strip()
            else:
                val = w["entry"].get().strip()
            old_val, old_edited, _ = self.store.get(item_id)
            if val == "":
                if old_val is not None and not old_edited:
                    # 用户清空了一个已识别值 = 显式解绑/清空，记为已改空值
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
        """操作进行中：禁用 5 个操作按钮（防重复点开两个识别线程），
        并让状态轮询不再覆盖“正在识别/套用…”的操作状态。"""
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
