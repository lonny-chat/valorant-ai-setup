"""
无畏契约 AI 设置助手 v3
========================
成品软件,双击即用,不用再装任何东西:
  - OCR 已内置(RapidOCR + ONNX),不用装 Tesseract
  - 点“识别当前设置”:自动检测游戏进程,没开就自动启动游戏,
    自动把游戏窗口提到前面、自动打开设置,AI 读全部设置显示在软件里
  - 在软件里直接改,改完点“套用到游戏”,同理自动开游戏、自动进设置、自动改好
  - 开“自动监控”后换号会自动再套用

覆盖全部 6 个主标签:通用 / 控制 / 准星 / 画面 / 音频 / 查看。
只模拟鼠标点击、滚轮和按键,和人手动改设置完全一样。
不读游戏内存、不改游戏文件,不是外挂。AI 在本地运行,不联网。
"""
import json
import os
import sys
import threading
import time
import tkinter as tk
from tkinter import ttk, messagebox

APP_DIR = os.path.dirname(os.path.abspath(__file__))
PROFILE_FILE = os.path.join(APP_DIR, "我的设置.json")
LOG_FILE = os.path.join(APP_DIR, "运行日志.txt")

# ---------------- 配色(参考图:深色 + 金色点缀) ----------------
BG = "#0f0f13"
CARD = "#1a1a20"
CARD2 = "#222228"
GOLD = "#e8a33d"
GOLD_DIM = "#b9832f"
TEXT = "#f2f2f2"
MUTED = "#9a9aa5"
GREEN = "#3ddc84"
RED = "#ff5c5c"
ENTRY_BG = "#26262e"
BTN_BG = "#2a2a33"

# ---------------- 设置项定义 ----------------
# 类型: key=键位(点格子按新键) slider=滑杆(点数字框输入数值)
#       toggle=开/关(点对应按钮) choice=多选(点对应选项)
# 每个设置项: (中文名, 类型, 默认值, 所属主标签, 所属子标签)
SETTINGS_DEF = [
    # ---- 通用 ----
    ("灵敏度", "slider", "0.14", "通用", ""),
    ("狙击开镜灵敏度倍数", "slider", "1", "通用", ""),
    ("开镜灵敏度倍数", "slider", "1", "通用", ""),
    ("小地图尺寸", "slider", "1.2", "通用", ""),
    ("小地图缩放", "slider", "0.9", "通用", ""),
    ("反转鼠标", "toggle", "关", "通用", ""),
    ("第一人称惯用手", "choice", "右手习惯", "通用", ""),
    # ---- 控制 / 操作 ----
    ("前进", "key", "W", "控制", "操作"),
    ("后退", "key", "S", "控制", "操作"),
    ("向左平移", "key", "A", "控制", "操作"),
    ("向右平移", "key", "D", "控制", "操作"),
    ("跳跃", "key", "空格", "控制", "操作"),
    ("蹲伏", "key", "左Shift", "控制", "操作"),
    ("步行", "key", "左Ctrl", "控制", "操作"),
    ("向上飞", "key", "空格", "控制", "操作"),
    ("向下飞", "key", "左Shift", "控制", "操作"),
    ("使用/装备技能 1", "key", "鼠标中键", "控制", "操作"),
    ("使用/装备技能 2", "key", "V", "控制", "操作"),
    ("使用/装备技能 3", "key", "鼠标侧键1", "控制", "操作"),
    ("使用/装备技能：终极技能", "key", "X", "控制", "操作"),
    # ---- 控制 / 装备 ----
    ("射击", "key", "鼠标左键", "控制", "装备"),
    ("辅助射击", "key", "鼠标右键", "控制", "装备"),
    ("换弹", "key", "R", "控制", "装备"),
    ("装备主要武器", "key", "Q", "控制", "装备"),
    ("装备次要武器", "key", "2", "控制", "装备"),
    ("装备近战武器", "key", "3", "控制", "装备"),
    ("装备最近使用武器", "key", "4", "控制", "装备"),
    ("丢弃装备的物品", "key", "G", "控制", "装备"),
    ("查看", "key", "E", "控制", "装备"),
    ("使用物品（按住）", "key", "F", "控制", "装备"),
    ("使用屠龙者", "key", "F", "控制", "装备"),
    # ---- 控制 / 界面 ----
    ("战斗记录", "key", "N", "控制", "界面"),
    ("技能描述提示", "key", "F1", "控制", "界面"),
    ("打开军械库（按住）", "key", "B", "控制", "界面"),
    ("打开地图（切换）", "key", "M", "控制", "界面"),
    ("显示计分板（按住）", "key", "Tab", "控制", "界面"),
    ("投票选项1", "key", "F5", "控制", "界面"),
    ("投票选项2", "key", "F6", "控制", "界面"),
    ("投票选项3", "key", "F7", "控制", "界面"),
    ("投票选项4", "key", "F8", "控制", "界面"),
    # ---- 控制 / 沟通 ----
    ("房间语音按住发言键", "key", "Y", "控制", "沟通"),
    ("队伍语音按住发言键", "key", "左Alt", "控制", "沟通"),
    ("信号（点击）/信号轮盘（长按）", "key", "Z", "控制", "沟通"),
    ("信号轮盘按住延迟", "slider", "125", "控制", "沟通"),
    # ---- 准星 / 主要 ----
    ("准星颜色", "choice", "白", "准星", "主要"),
    ("轮廓", "toggle", "开", "准星", "主要"),
    ("轮廓不透明度", "slider", "1", "准星", "主要"),
    ("轮廓厚度", "slider", "1", "准星", "主要"),
    ("中心点", "toggle", "开", "准星", "主要"),
    ("中心点不透明度", "slider", "1", "准星", "主要"),
    ("中心点厚度", "slider", "2", "准星", "主要"),
    ("内线长度", "slider", "3", "准星", "主要"),
    ("内线厚度", "slider", "2", "准星", "主要"),
    ("内线偏移", "slider", "2", "准星", "主要"),
    ("外线不透明度", "slider", "0.3", "准星", "主要"),
    ("外线长度", "slider", "2", "准星", "主要"),
    ("外线厚度", "slider", "2", "准星", "主要"),
    ("外线偏移", "slider", "10", "准星", "主要"),
    # ---- 准星 / 狙击瞄准镜 ----
    ("狙击中心点颜色", "choice", "红", "准星", "狙击瞄准镜"),
    ("狙击中心点不透明度", "slider", "0.7", "准星", "狙击瞄准镜"),
    ("狙击中心点厚度", "slider", "1", "准星", "狙击瞄准镜"),
    # ---- 画面 / 通用 ----
    ("显示模式", "choice", "全屏窗口模式", "画面", "通用"),
    ("材质质量", "choice", "高", "画面", "图形质量"),
    ("纹理质量", "choice", "高", "画面", "图形质量"),
    ("细节质量", "choice", "高", "画面", "图形质量"),
    ("界面质量", "choice", "高", "画面", "图形质量"),
    ("抗锯齿", "choice", "MSAA 4x", "画面", "图形质量"),
    ("各向异性过滤", "choice", "8x", "画面", "图形质量"),
    ("垂直同步", "toggle", "关", "画面", "图形质量"),
    # ---- 音频 ----
    ("麦克风灵敏度阈值", "slider", "50", "音频", "语音聊天"),
    ("主音量", "slider", "100", "音频", "音效"),
    # ---- 查看 ----
    ("观看者角色镜头灵敏度", "slider", "0.69", "查看", "通用"),
]

MAIN_TABS = ["通用", "控制", "准星", "画面", "音频", "查看"]
CONTROL_SUBS = ["操作", "装备", "界面", "沟通"]
CROSSHAIR_SUBS = ["通用", "主要", "开镜瞄准", "狙击瞄准镜"]
VIDEO_SUBS = ["通用", "图形质量", "数据"]
AUDIO_SUBS = ["音效", "语音聊天", "语音"]
SPECTATE_SUBS = ["通用", "控制"]

KEY_SEND = {
    "空格": "space", "左Ctrl": "ctrl", "左Shift": "shift", "左Alt": "alt",
    "鼠标左键": "left", "鼠标右键": "right", "鼠标中键": "middle",
    "鼠标侧键1": "x1", "鼠标侧键2": "x2", "鼠标滚轮向上": "wheelup",
    "鼠标滚轮向下": "wheeldown", "Caps Lock": "capslock",
    "Tab": "tab", "Home": "home",
}


def log(msg):
    line = time.strftime("[%H:%M:%S] ") + msg
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass
    return line


def default_profile():
    return {name: val for name, _, val, _, _ in SETTINGS_DEF}


def load_profile():
    if os.path.exists(PROFILE_FILE):
        try:
            with open(PROFILE_FILE, "r", encoding="utf-8") as f:
                p = json.load(f)
                d = default_profile()
                d.update(p)
                return d
        except Exception:
            pass
    return default_profile()


def save_profile(p):
    with open(PROFILE_FILE, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)


def similar(a, b):
    """模糊匹配:去掉空格/括号后包含即算相同,容忍 OCR 错字。"""
    import re
    def norm(s):
        s = re.sub(r"[\s()（）]", "", str(s))
        return s
    na, nb = norm(a), norm(b)
    if not na or not nb:
        return False
    if na == nb:
        return True
    # 短名包含
    if len(na) >= 2 and (na in nb or nb in na):
        return True
    # 共同字符占比
    common = len(set(na) & set(nb))
    return common / max(len(set(na)), len(set(nb))) >= 0.7


class AIEngine:
    """内置 AI:RapidOCR 读屏 + 灵活匹配 + 自动点击/输入。"""

    def __init__(self, on_log, on_status):
        self.on_log = on_log
        self.on_status = on_status
        self._stop = False
        self._ocr = None
        self._gui = None

    def _log(self, msg):
        line = log(msg)
        if self.on_log:
            self.on_log(line)

    def _status(self, msg):
        if self.on_status:
            self.on_status(msg)

    def _import_gui(self):
        if self._gui is None:
            import pyautogui
            import mss
            from PIL import Image
            pyautogui.FAILSAFE = False
            self._gui = (pyautogui, mss, Image)
        return self._gui

    def ocr(self):
        if self._ocr is None:
            from rapidocr_onnxruntime import RapidOCR
            self._ocr = RapidOCR()
        return self._ocr

    # ---------- 游戏检测(多种方式,任一命中即算) ----------
    # ---------- 游戏进程(查过:游戏本体进程叫 VALORANT-Win64-Shipping.exe,
    # 启动器是 VALORANT.exe,Riot 客户端是 RiotClientServices.exe) ----------
    GAME_PROCESSES = [
        "VALORANT-Win64-Shipping.exe",  # 游戏本体(主窗口进程)
        "VALORANT.exe",                 # 启动器/游戏入口
        "RiotClientServices.exe",       # Riot 客户端
    ]
    GAME_LAUNCH_PATHS = [
        r"C:\Riot Games\VALORANT\live\VALORANT.exe",
        r"D:\Riot Games\VALORANT\live\VALORANT.exe",
        r"E:\Riot Games\VALORANT\live\VALORANT.exe",
        r"C:\Riot Games\Riot Client\RiotClientServices.exe",
        r"D:\Riot Games\Riot Client\RiotClientServices.exe",
        r"E:\Riot Games\Riot Client\RiotClientServices.exe",
    ]

    def find_game_processes(self):
        """返回当前在跑的无畏契约相关进程名列表。"""
        import subprocess
        found = []
        try:
            out = subprocess.check_output(["tasklist"], text=True, errors="ignore")
            upper = out.upper()
            for p in self.GAME_PROCESSES:
                if p.upper() in upper:
                    found.append(p)
        except Exception as e:
            self._log(f"查进程出错: {e}")
        return found

    def is_valorant_running(self):
        found = self.find_game_processes()
        if found:
            self._log("检测到游戏进程: " + "、".join(found))
            return True
        # 兜底:窗口标题含 VALORANT / 无畏契约
        try:
            import ctypes
            user32 = ctypes.windll.user32
            titles = []
            def enum_cb(hwnd, _):
                try:
                    length = user32.GetWindowTextLengthW(hwnd)
                    if length > 0:
                        buf = ctypes.create_unicode_buffer(length + 1)
                        user32.GetWindowTextW(hwnd, buf, length + 1)
                        if "VALORANT" in buf.value or "无畏契约" in buf.value:
                            titles.append(buf.value)
                except Exception:
                    pass
                return True
            cb = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(enum_cb)
            user32.EnumWindows(cb, 0)
            if titles:
                self._log("检测到游戏窗口: " + "、".join(titles))
                return True
        except Exception:
            pass
        return False

    def focus_game(self):
        """把无畏契约窗口提到最前面,确保按键发给游戏。"""
        try:
            import ctypes
            user32 = ctypes.windll.user32
            target = []
            def enum_cb(hwnd, _):
                try:
                    length = user32.GetWindowTextLengthW(hwnd)
                    if length > 0:
                        buf = ctypes.create_unicode_buffer(length + 1)
                        user32.GetWindowTextW(hwnd, buf, length + 1)
                        if "VALORANT" in buf.value or "无畏契约" in buf.value:
                            target.append(hwnd)
                except Exception:
                    pass
                return True
            cb = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(enum_cb)
            user32.EnumWindows(cb, 0)
            if target:
                hwnd = target[0]
                user32.ShowWindow(hwnd, 9)  # SW_RESTORE
                user32.SetForegroundWindow(hwnd)
                time.sleep(0.8)
                self._log("已把游戏窗口提到前面。")
                return True
        except Exception as e:
            self._log(f"切到游戏窗口失败: {e}")
        return False

    def launch_game(self):
        """游戏没开时自动启动:先找本机安装路径,找不到就用系统搜索。"""
        import subprocess
        for path in self.GAME_LAUNCH_PATHS:
            if os.path.exists(path):
                self._log(f"找到游戏: {path},正在启动…")
                try:
                    subprocess.Popen([path], shell=False)
                except Exception as e:
                    self._log(f"启动失败: {e}")
                    continue
                return True
        # 兜底:在 C/D/E 盘搜 VALORANT.exe(只搜 Riot Games 目录,快)
        self._log("常见路径没找到游戏,正在全盘搜 VALORANT.exe…")
        for drive in ("C", "D", "E"):
            base = f"{drive}:\\Riot Games"
            if not os.path.isdir(base):
                continue
            for root, _, files in os.walk(base):
                if "VALORANT.exe" in files:
                    path = os.path.join(root, "VALORANT.exe")
                    self._log(f"找到游戏: {path},正在启动…")
                    subprocess.Popen([path], shell=False)
                    return True
                if root.count(os.sep) - base.count(os.sep) > 3:
                    del _[:]
        return False

    def ensure_game_running(self, wait_seconds=150):
        """点识别/套用时先保证游戏在跑:没开就自动启动并等它起来。"""
        self._status("正在检测游戏…")
        if self.is_valorant_running():
            self._log("游戏已在运行。")
            self.focus_game()
            return True
        self._log("游戏还没开,正在自动启动无畏契约…")
        self._status("正在启动游戏…")
        if not self.launch_game():
            self._log("没找到游戏安装位置,请先手动打开一次游戏。")
            self._status("没找到游戏")
            return False
        # 等游戏进程出现
        for i in range(wait_seconds // 5):
            time.sleep(5)
            if self.is_valorant_running():
                self._log("游戏已启动。")
                time.sleep(3)
                self.focus_game()
                return True
            if i % 6 == 5:
                self._log(f"还在等游戏启动…({(i + 1) * 5}s)")
        self._log("等了很久游戏还没起来,请手动打开游戏后再试。")
        self._status("游戏未启动")
        return False

    def screenshot(self):
        pyautogui, mss, Image = self._import_gui()
        with mss.mss() as sct:
            shot = sct.grab(sct.monitors[1])
            return Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

    def ocr_words(self, img):
        """返回 [{text,x,y,w,h}]。"""
        import numpy as np
        arr = np.array(img)
        result, _ = self.ocr()(arr)
        words = []
        if not result:
            return words
        for box, text, conf in result:
            if conf < 0.5 or not text.strip():
                continue
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]
            words.append({"text": text.strip(),
                          "x": int(min(xs)), "y": int(min(ys)),
                          "w": int(max(xs) - min(xs)),
                          "h": int(max(ys) - min(ys))})
        return words

    def ocr_text(self, img):
        return " ".join(w["text"] for w in self.ocr_words(img))

    def click_text(self, text, img=None, fuzzy=True):
        if img is None:
            img = self.screenshot()
        pyautogui, mss, Image = self._import_gui()
        best = None
        for w in self.ocr_words(img):
            hit = similar(w["text"], text) if fuzzy else (w["text"] == text)
            if hit:
                best = w
                break
        if best:
            pyautogui.click(best["x"] + best["w"] // 2, best["y"] + best["h"] // 2)
            time.sleep(0.8)
            return True
        return False

    # ---------- 读一屏:把“设置名 -> (当前值, 点击x, 点击y, 类型)”找出来 ----------
    def read_screen(self, want_names):
        """
        读当前一屏。Valorant 设置行结构:左边是设置名,
        右边是值(键位格子 / 数字框 / 开关按钮)。
        返回 {设置名: (值, x, y)}。
        """
        pyautogui, mss, Image = self._import_gui()
        img = self.screenshot()
        words = self.ocr_words(img)
        # 按行分组
        rows = {}
        for w in words:
            key = round(w["y"] / 10)
            rows.setdefault(key, []).append(w)
        result = {}
        for key in rows:
            row = sorted(rows[key], key=lambda w: w["x"])
            line = "".join(w["text"] for w in row)
            for name in want_names:
                if name in result:
                    continue
                if not similar(name, line) and name not in line:
                    continue
                # 找到设置名在行内的结束 x
                name_end_x = 0
                for w in row:
                    if w["text"] in name or similar(w["text"], name):
                        name_end_x = max(name_end_x, w["x"] + w["w"])
                cands = [w for w in row if w["x"] > name_end_x + 30]
                if not cands:
                    continue
                c = cands[0]
                result[name] = (c["text"], c["x"] + c["w"] // 2,
                                c["y"] + c["h"] // 2)
                break
        return result

    # ---------- 打开设置 ----------
    def open_settings(self):
        pyautogui, mss, Image = self._import_gui()
        self.focus_game()
        pyautogui.press("esc")
        time.sleep(1.2)
        img = self.screenshot()
        if self.click_text("设置", img):
            self._log("已打开设置。")
        time.sleep(1.0)

    def close_settings(self):
        img = self.screenshot()
        if self.click_text("关闭设置", img):
            self._log("已关闭设置。")
            return True
        pyautogui, mss, Image = self._import_gui()
        pyautogui.press("esc")
        return False

    def goto_tab(self, main_tab, sub_tab=""):
        img = self.screenshot()
        if self.click_text(main_tab, img):
            time.sleep(1.0)
        if sub_tab:
            img = self.screenshot()
            if self.click_text(sub_tab, img):
                time.sleep(1.0)
            else:
                return False
        return True

    def scroll_to_top(self):
        pyautogui, mss, Image = self._import_gui()
        w, h = pyautogui.size()
        pyautogui.moveTo(w // 2, h // 2)
        pyautogui.scroll(12)
        time.sleep(0.5)

    # ---------- 识别:遍历全部标签,滚轮读全,回填 profile ----------
    def recognize_all(self, profile):
        """返回 (新 profile, 已识别数量, 未找到的列表)。"""
        if not self.ensure_game_running():
            self._log("游戏没开起来,识别取消。")
            self._status("未检测到游戏")
            return profile, 0, []
        self._status("正在识别…")
        self._log("开始识别当前设置…")
        self.open_settings()
        time.sleep(1)
        # 遍历: (主标签, 子标签列表)
        plan = [
            ("通用", [""]),
            ("控制", CONTROL_SUBS),
            ("准星", CROSSHAIR_SUBS),
            ("画面", VIDEO_SUBS),
            ("音频", AUDIO_SUBS),
            ("查看", SPECTATE_SUBS),
        ]
        new_profile = dict(profile)
        found_count = 0
        seen = set()
        for main_tab, subs in plan:
            if self._stop:
                break
            for sub in subs:
                if self._stop:
                    break
                self._status(f"正在识别:{main_tab} {sub}")
                self._log(f"--- 识别 {main_tab} / {sub or '全部'} ---")
                if not self.goto_tab(main_tab, sub):
                    self._log(f"没找到 {main_tab}/{sub},跳过。")
                    continue
                self.scroll_to_top()
                # 滚动读全
                no_new = 0
                for _ in range(30):
                    if self._stop:
                        break
                    want = [n for n, _, _, mt, st in SETTINGS_DEF
                            if mt == main_tab and (not st or st == sub)
                            and n not in seen]
                    if not want:
                        break
                    before = len(seen)
                    got = self.read_screen(want)
                    for name, (val, x, y) in got.items():
                        new_profile[name] = val
                        seen.add(name)
                        found_count += 1
                        self._log(f"识别到 [{name}] = {val}")
                    if len(seen) == before:
                        no_new += 1
                    else:
                        no_new = 0
                    if no_new >= 2:
                        break
                    pyautogui, mss, Image = self._import_gui()
                    w, h = pyautogui.size()
                    pyautogui.moveTo(w // 2, h // 2)
                    pyautogui.scroll(-3)
                    time.sleep(0.7)
        missing = [n for n, _, _, _, _ in SETTINGS_DEF if n not in seen]
        self._log(f"识别完成,共识别到 {found_count} 项,未找到 {len(missing)} 项。")
        if missing:
            self._log("未找到: " + "、".join(missing))
        self.close_settings()
        self._status("识别完成")
        return new_profile, found_count, missing

    # ---------- 套用:按软件里显示的 profile 改游戏 ----------
    def apply_all(self, profile):
        if not self.ensure_game_running():
            self._log("游戏没开起来,套用取消。")
            self._status("未检测到游戏")
            return 0
        self._status("正在套用…")
        self._log("开始套用软件里的设置…")
        self.open_settings()
        time.sleep(1)
        plan = [
            ("通用", [""]),
            ("控制", CONTROL_SUBS),
            ("准星", CROSSHAIR_SUBS),
            ("画面", VIDEO_SUBS),
            ("音频", AUDIO_SUBS),
            ("查看", SPECTATE_SUBS),
        ]
        applied = 0
        for main_tab, subs in plan:
            if self._stop:
                break
            for sub in subs:
                if self._stop:
                    break
                self._status(f"正在套用:{main_tab} {sub}")
                if not self.goto_tab(main_tab, sub):
                    continue
                self.scroll_to_top()
                no_new = 0
                done_here = set()
                for _ in range(30):
                    if self._stop:
                        break
                    want = [n for n, _, _, mt, st in SETTINGS_DEF
                            if mt == main_tab and (not st or st == sub)
                            and n not in done_here]
                    if not want:
                        break
                    before = len(done_here)
                    got = self.read_screen(want)
                    for name, (cur, x, y) in got.items():
                        done_here.add(name)
                        want_val = profile.get(name, "")
                        if want_val is None or str(want_val).strip() == "":
                            continue
                        typ = next(t for n, t, _, _, _ in SETTINGS_DEF if n == name)
                        if self._same(cur, want_val, typ):
                            continue
                        self._log(f"改 [{name}]: {cur} -> {want_val}")
                        if self._set_one(name, typ, want_val, x, y):
                            applied += 1
                    if len(done_here) == before:
                        no_new += 1
                    else:
                        no_new = 0
                    if no_new >= 2:
                        break
                    pyautogui, mss, Image = self._import_gui()
                    w, h = pyautogui.size()
                    pyautogui.moveTo(w // 2, h // 2)
                    pyautogui.scroll(-3)
                    time.sleep(0.7)
        self._log(f"套用完成,共改了 {applied} 项。")
        self.close_settings()
        self._status("套用完成")
        return applied

    def _same(self, cur, want, typ):
        c = str(cur).strip()
        w = str(want).strip()
        if typ == "key":
            return c.lower() == w.lower() or similar(c, w)
        if typ == "slider":
            try:
                return abs(float(c) - float(w)) < 0.001
            except Exception:
                return c == w
        return c == w or similar(c, w)

    def _set_one(self, name, typ, want, x, y):
        pyautogui, mss, Image = self._import_gui()
        try:
            if typ == "key":
                pyautogui.click(x, y)
                time.sleep(0.5)
                key = KEY_SEND.get(want, want.lower())
                if key in ("x1", "x2"):
                    pyautogui.click(button="x1" if key == "x1" else "x2")
                elif key == "wheelup":
                    pyautogui.scroll(1)
                elif key == "wheeldown":
                    pyautogui.scroll(-1)
                elif key == "middle":
                    pyautogui.click(button="middle")
                else:
                    pyautogui.press(key)
                time.sleep(0.5)
                return True
            if typ == "slider":
                # 点数字框,全选后输入数值
                pyautogui.click(x, y)
                time.sleep(0.4)
                pyautogui.hotkey("ctrl", "a")
                pyautogui.typewrite(str(want), interval=0.05)
                pyautogui.press("enter")
                time.sleep(0.5)
                return True
            if typ in ("toggle", "choice"):
                # 点这个值所在的格子;如果 OCR 读到的就是选项本身,直接点它
                pyautogui.click(x, y)
                time.sleep(0.6)
                # 如果是下拉框,点开后选目标选项
                img = self.screenshot()
                if self.click_text(str(want), img):
                    time.sleep(0.5)
                return True
        except Exception as e:
            self._log(f"改 [{name}] 出错: {e}")
            return False
        return False

    def watch_loop(self, profile, interval=20):
        self._log("自动监控已开始,换号后会自动套用。")
        while not self._stop:
            try:
                if self.is_valorant_running():
                    # 只在设置界面打开时检查,避免干扰游戏
                    img = self.screenshot()
                    if "关闭设置" in self.ocr_text(img):
                        n = self.apply_all(profile)
                        if n:
                            self._log(f"监控:已自动改好 {n} 项。")
                time.sleep(interval)
            except Exception as e:
                self._log(f"监控出错: {e}")
                time.sleep(5)
        self._log("自动监控已停止。")

    def stop(self):
        self._stop = True


# ---------------- 界面(深色 + 金色,参考图风格) ----------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Valorant 设置助手")
        self.geometry("860x620")
        self.minsize(820, 580)
        self.configure(bg=BG)
        self.profile = load_profile()
        self.engine = AIEngine(self._on_log, self._on_status)
        self.watch_thread = None
        self.entries = {}
        self.current_tab = "控制"
        self._build()
        self._refresh_game_status()

    def _style(self):
        st = ttk.Style(self)
        st.theme_use("clam")
        st.configure("TFrame", background=BG)
        st.configure("Card.TFrame", background=CARD)
        st.configure("TLabel", background=BG, foreground=TEXT, font=("Microsoft YaHei", 10))
        st.configure("Title.TLabel", font=("Microsoft YaHei", 18, "bold"))
        st.configure("Muted.TLabel", foreground=MUTED, font=("Microsoft YaHei", 9))
        st.configure("Gold.TButton", background=GOLD, foreground="#1a1a1a",
                     font=("Microsoft YaHei", 11, "bold"), borderwidth=0, padding=10)
        st.map("Gold.TButton", background=[("active", GOLD_DIM)])
        st.configure("Dark.TButton", background=BTN_BG, foreground=TEXT,
                     font=("Microsoft YaHei", 10), borderwidth=0, padding=8)
        st.map("Dark.TButton", background=[("active", "#3a3a44")])
        st.configure("Tab.TButton", background=CARD, foreground=MUTED,
                     font=("Microsoft YaHei", 10), borderwidth=0, padding=8)
        st.map("Tab.TButton", background=[("active", CARD2)],
               foreground=[("active", TEXT)])
        st.configure("TEntry", fieldbackground=ENTRY_BG, foreground=TEXT,
                     borderwidth=0, font=("Microsoft YaHei", 10))

    def _build(self):
        self._style()
        # 顶栏
        top = ttk.Frame(self)
        top.pack(fill="x", padx=20, pady=14)
        ttk.Label(top, text="Valorant 设置助手", style="Title.TLabel").pack(side="left")
        self.status_lbl = ttk.Label(top, text="● 检测游戏中…", foreground=MUTED)
        self.status_lbl.pack(side="right")
        sub = ttk.Label(self, text="识别游戏设置 → 在软件里改 → 一键套用到游戏,换号自动同步",
                        style="Muted.TLabel")
        sub.pack(anchor="w", padx=20)
        # 操作按钮
        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=20, pady=12)
        ttk.Button(btns, text="识别当前设置", style="Gold.TButton",
                   command=self._recognize).pack(side="left", padx=(0, 10))
        ttk.Button(btns, text="套用到游戏", style="Gold.TButton",
                   command=self._apply).pack(side="left", padx=(0, 10))
        self.watch_btn = ttk.Button(btns, text="开始自动监控", style="Dark.TButton",
                                    command=self._toggle_watch)
        self.watch_btn.pack(side="left", padx=(0, 10))
        ttk.Button(btns, text="保存方案", style="Dark.TButton",
                   command=self._save).pack(side="left")
        # 主区:左标签 + 右编辑
        main = ttk.Frame(self)
        main.pack(fill="both", expand=True, padx=20)
        tabs = ttk.Frame(main)
        tabs.pack(side="left", fill="y", padx=(0, 12))
        self.tab_btns = {}
        for t in MAIN_TABS:
            b = ttk.Button(tabs, text=t, style="Tab.TButton",
                           command=lambda t=t: self._switch_tab(t))
            b.pack(fill="x", pady=3)
            self.tab_btns[t] = b
        # 编辑区(卡片)
        card = ttk.Frame(main, style="Card.TFrame")
        card.pack(side="left", fill="both", expand=True)
        canvas = tk.Canvas(card, bg=CARD, highlightthickness=0)
        scroll = ttk.Scrollbar(card, orient="vertical", command=canvas.yview)
        self.inner = ttk.Frame(canvas, style="Card.TFrame")
        self.inner.bind("<Configure>",
                        lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=self.inner, anchor="nw")
        canvas.configure(yscrollcommand=scroll.set)
        canvas.pack(side="left", fill="both", expand=True, padx=8, pady=8)
        scroll.pack(side="right", fill="y")
        # 日志
        log_frm = ttk.LabelFrame(self, text="运行日志")
        log_frm.pack(fill="x", padx=20, pady=(8, 14))
        self.log_box = tk.Text(log_frm, height=6, state="disabled", bg=CARD,
                               fg=TEXT, font=("Consolas", 9), borderwidth=0)
        self.log_box.pack(fill="x", padx=6, pady=6)
        self._render_tab()
        self._on_log(log("软件已启动。点“识别当前设置”读游戏里的设置,改完点“套用到游戏”。"))

    def _switch_tab(self, tab):
        self.current_tab = tab
        self._render_tab()

    def _render_tab(self):
        for w in self.inner.winfo_children():
            w.destroy()
        self.entries = {}
        items = [(n, t, v) for n, t, v, mt, st in SETTINGS_DEF if mt == self.current_tab]
        # 按子标签分组显示
        subs = []
        for n, t, v, mt, st in SETTINGS_DEF:
            if mt == self.current_tab and st and st not in subs:
                subs.append(st)
        row = 0
        if subs:
            for sub in subs:
                ttk.Label(self.inner, text=f"— {sub} —",
                          background=CARD, foreground=GOLD,
                          font=("Microsoft YaHei", 10, "bold")).grid(
                              row=row, column=0, columnspan=2, sticky="w",
                              padx=8, pady=(10, 2))
                row += 1
                for n, t, v, mt, st in SETTINGS_DEF:
                    if mt == self.current_tab and st == sub:
                        self._add_row(n, t, row)
                        row += 1
        else:
            for n, t, v in items:
                self._add_row(n, t, row)
                row += 1

    def _add_row(self, name, typ, row):
        ttk.Label(self.inner, text=name, background=CARD, foreground=TEXT).grid(
            row=row, column=0, sticky="w", padx=8, pady=4)
        e = ttk.Entry(self.inner, width=22)
        e.insert(0, str(self.profile.get(name, "")))
        e.grid(row=row, column=1, sticky="w", padx=8, pady=4)
        self.entries[name] = e

    def _collect(self):
        p = dict(self.profile)
        for name, e in self.entries.items():
            p[name] = e.get().strip()
        return p

    def _on_log(self, line):
        def _append():
            self.log_box.configure(state="normal")
            self.log_box.insert("end", line + "\n")
            self.log_box.see("end")
            self.log_box.configure(state="disabled")
        self.after(0, _append)

    def _on_status(self, msg):
        def _set():
            self.status_lbl.configure(text="● " + msg)
        self.after(0, _set)

    def _refresh_game_status(self):
        def check():
            found = self.engine.find_game_processes()
            ok = bool(found)
            self.after(0, lambda: self.status_lbl.configure(
                text="● 游戏运行中:" + "/".join(f.replace(".exe", "") for f in found) if ok else "● 未检测到游戏",
                foreground=GREEN if ok else RED))
        threading.Thread(target=check, daemon=True).start()
        self.after(5000, self._refresh_game_status)

    def _save(self):
        self.profile = self._collect()
        save_profile(self.profile)
        messagebox.showinfo("已保存", "方案已保存。")

    def _recognize(self):
        def run():
            self._on_status("正在识别…")
            new_profile, n, missing = self.engine.recognize_all(self.profile)
            self.profile = new_profile
            save_profile(self.profile)
            self.after(0, self._render_tab)
            if n == 0:
                self.after(0, lambda: messagebox.showwarning(
                    "识别失败", "没识别到任何设置。\n请确认游戏已打开并在设置界面,再试一次。"))
            else:
                self.after(0, lambda: messagebox.showinfo(
                    "识别完成", f"识别到 {n} 项设置,已显示在软件里。\n你可以直接改,改完点“套用到游戏”。"))
        threading.Thread(target=run, daemon=True).start()

    def _apply(self):
        def run():
            self._on_status("正在套用…")
            self.profile = self._collect()
            save_profile(self.profile)
            n = self.engine.apply_all(self.profile)
            if n == 0:
                self.after(0, lambda: messagebox.showwarning(
                    "套用失败", "没改任何设置。\n请确认游戏已打开,再试一次。"))
            else:
                self.after(0, lambda: messagebox.showinfo(
                    "套用完成", f"已改好 {n} 项设置。"))
        threading.Thread(target=run, daemon=True).start()

    def _toggle_watch(self):
        if self.watch_thread and self.watch_thread.is_alive():
            self.engine.stop()
            self.watch_btn.configure(text="开始自动监控")
            return
        self.profile = self._collect()
        save_profile(self.profile)
        self.engine._stop = False
        self.watch_thread = threading.Thread(
            target=self.engine.watch_loop, args=(self.profile,), daemon=True)
        self.watch_thread.start()
        self.watch_btn.configure(text="停止自动监控")

    def on_close(self):
        try:
            self.engine.stop()
        except Exception:
            pass
        self.destroy()


def main():
    if sys.platform != "win32":
        print("这个软件是给 Windows 用的,请在 Windows 电脑上运行。")
        return
    app = App()
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()


if __name__ == "__main__":
    main()
