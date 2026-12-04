"""
无畏契约 AI 自动改键软件 v2
============================
全程自动化,双击即用,不用手动截图、不用手动点:
  1. 自动检测无畏契约是否在运行
  2. 自动按 Esc 打开设置,进“控制”页
  3. 自动遍历全部 4 个子标签:操作 / 装备 / 界面 / 沟通
  4. 每个子标签里自动滚轮向下滚动,逐屏 OCR 读出全部键位
     (界面很长,一次只能看到一部分,必须滚动才能读全)
  5. 和你的方案对比,不一样就自动点改
  6. 改完自动关闭设置,常驻监控模式下换号会自动再改

内置 AI = OCR 文字识别 + 坐标映射,在本地运行,不联网、不上传。
只模拟鼠标点击、滚轮和按键,和人手动改设置完全一样。
不读游戏内存、不改游戏文件,不是外挂。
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

# 默认键位方案(覆盖 4 个子标签的常见项)
DEFAULT_PROFILE = {
    # 操作
    "前进": "W", "后退": "S", "向左": "A", "向右": "D",
    "跳跃": "Space", "下蹲": "Ctrl", "行走": "Shift",
    "互动": "F", "装弹": "R",
    # 装备
    "主武器": "1", "副武器": "2", "近战武器": "3",
    "技能1": "Q", "技能2": "E", "技能3": "C", "大招": "X",
    # 沟通
    "房间语音按住发言键": "Y",
    "队伍语音按住发言键": "Alt",
    "信号（点击）/信号轮盘（长按）": "Z",
}

# 控制页的 4 个子标签
SUB_TABS = ["操作", "装备", "界面", "沟通"]

# OCR 读键位时用来规范化的映射
KEY_NORMALIZE = {
    "左Alt": "Alt", "左 Alt": "Alt", "左Ctrl": "Ctrl", "左 Ctrl": "Ctrl",
    "左Shift": "Shift", "左 Shift": "Shift", "空格": "Space",
    "鼠标左键": "LButton", "鼠标右键": "RButton",
    "Caps Lock": "CapsLock", "大写锁定": "CapsLock",
}


def log(msg):
    line = time.strftime("[%H:%M:%S] ") + msg
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass
    return line


def load_profile():
    if os.path.exists(PROFILE_FILE):
        try:
            with open(PROFILE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return dict(DEFAULT_PROFILE)


def save_profile(p):
    with open(PROFILE_FILE, "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=2)


def norm_key(k):
    k = (k or "").strip()
    return KEY_NORMALIZE.get(k, k)


class AIEngine:
    """内置 AI:自动截图 + 滚轮滚动 + OCR 读键位 + 自动点击修正。"""

    def __init__(self, on_log):
        self.on_log = on_log
        self._stop = False
        self._gui = None

    def _log(self, msg):
        line = log(msg)
        if self.on_log:
            self.on_log(line)

    def _import_gui(self):
        if self._gui is None:
            import pyautogui
            import mss
            from PIL import Image
            import pytesseract
            pyautogui.FAILSAFE = False
            self._gui = (pyautogui, mss, Image, pytesseract)
        return self._gui

    # ---------- 基础 ----------
    def is_valorant_running(self):
        import subprocess
        try:
            out = subprocess.check_output(
                ["tasklist", "/FI", "IMAGENAME eq VALORANT-Win64-Shipping.exe"],
                text=True, errors="ignore")
            return "VALORANT-Win64-Shipping.exe" in out
        except Exception:
            return False

    def screenshot(self):
        pyautogui, mss, Image, pytesseract = self._import_gui()
        with mss.mss() as sct:
            shot = sct.grab(sct.monitors[1])
            return Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

    def ocr_words(self, img):
        """OCR,返回带坐标的词列表 [{text,x,y,w,h}]。"""
        pyautogui, mss, Image, pytesseract = self._import_gui()
        try:
            d = pytesseract.image_to_data(img, lang="chi_sim+eng",
                                          output_type=pytesseract.Output.DICT)
        except Exception as e:
            self._log(f"OCR 失败: {e}")
            return []
        words = []
        for i, t in enumerate(d["text"]):
            t = str(t).strip()
            if not t:
                continue
            try:
                conf = float(d["conf"][i])
            except Exception:
                conf = -1
            if conf < 30:
                continue
            words.append({"text": t, "x": int(d["left"][i]), "y": int(d["top"][i]),
                          "w": int(d["width"][i]), "h": int(d["height"][i])})
        return words

    def ocr_text(self, img):
        pyautogui, mss, Image, pytesseract = self._import_gui()
        try:
            return pytesseract.image_to_string(img, lang="chi_sim+eng")
        except Exception:
            return ""

    def click_text(self, text, img=None, contains=False):
        """在屏幕上找指定文字并点它,返回是否找到。"""
        if img is None:
            img = self.screenshot()
        pyautogui, mss, Image, pytesseract = self._import_gui()
        for w in self.ocr_words(img):
            hit = (text in w["text"]) if contains else (w["text"] == text)
            if hit:
                pyautogui.click(w["x"] + w["w"] // 2, w["y"] + w["h"] // 2)
                time.sleep(0.8)
                return True
        return False

    def on_settings_screen(self):
        """判断当前是不是设置界面(有“关闭设置”按钮)。"""
        img = self.screenshot()
        return "关闭设置" in self.ocr_text(img) or "控制" in self.ocr_text(img)

    # ---------- 打开设置 ----------
    def open_settings(self):
        pyautogui, mss, Image, pytesseract = self._import_gui()
        pyautogui.press("esc")
        time.sleep(1.2)
        img = self.screenshot()
        if self.click_text("设置", img):
            self._log("已打开设置。")
        time.sleep(1.0)
        img = self.screenshot()
        if self.click_text("控制", img):
            self._log("已进入“控制”页。")
        time.sleep(1.0)

    def close_settings(self):
        pyautogui, mss, Image, pytesseract = self._import_gui()
        img = self.screenshot()
        if self.click_text("关闭设置", img):
            self._log("已关闭设置。")
            return True
        pyautogui.press("esc")
        time.sleep(0.8)
        return False

    # ---------- 核心:读一屏的键位 ----------
    def read_screen_keybinds(self):
        """
        读当前一屏的键位,返回 {动作名: (键位文字, 点击x, 点击y)}。
        规则:动作名在左,同一行右侧的键位格子就是它的键。
        """
        pyautogui, mss, Image, pytesseract = self._import_gui()
        img = self.screenshot()
        words = self.ocr_words(img)
        result = {}
        # 按行分组(y 相差 12 以内算同一行)
        rows = {}
        for w in words:
            key = round(w["y"] / 12)
            rows.setdefault(key, []).append(w)
        for key in rows:
            row = sorted(rows[key], key=lambda w: w["x"])
            # 找这一行里有没有在方案中的动作名(动作名可能被 OCR 拆成多个词)
            line_text = "".join(w["text"] for w in row)
            for action in DEFAULT_PROFILE.keys():
                if action in line_text and action not in result:
                    # 动作名最右边的词的 x 之后,找第一个像键位的格子
                    # 键位格子是行内靠右的短词(1-10 字符),且不在动作名里
                    action_end_x = 0
                    for w in row:
                        if w["text"] in action:
                            action_end_x = max(action_end_x, w["x"] + w["w"])
                    # 键位值一般在行中部偏右的框里
                    candidates = [w for w in row if w["x"] > action_end_x + 40]
                    if not candidates:
                        continue
                    # 取第一个候选(主手键位)
                    c = candidates[0]
                    result[action] = (c["text"], c["x"] + c["w"] // 2,
                                      c["y"] + c["h"] // 2)
                    break
        return result

    def fix_one_screen(self, profile, seen):
        """读一屏,修正其中和方案不一致的键位。返回新修正的数量。"""
        pyautogui, mss, Image, pytesseract = self._import_gui()
        found = self.read_screen_keybinds()
        fixed = 0
        for action, (cur, x, y) in found.items():
            if action not in profile:
                continue
            seen.add(action)
            want = profile[action]
            if norm_key(cur).lower() == norm_key(want).lower():
                continue
            if cur.strip() in ("-", "—", ""):
                # 未绑定,直接点上
                pass
            self._log(f"改键 [{action}]: 当前[{cur}] -> 目标[{want}]")
            pyautogui.click(x, y)
            time.sleep(0.5)
            self._send_key(want)
            time.sleep(0.5)
            fixed += 1
        return fixed

    def _send_key(self, key):
        pyautogui, mss, Image, pytesseract = self._import_gui()
        mapping = {"Space": "space", "Ctrl": "ctrl", "Shift": "shift",
                   "Alt": "alt", "LButton": "left", "RButton": "right",
                   "CapsLock": "capslock"}
        pyautogui.press(mapping.get(key, key.lower()))

    # ---------- 遍历一个子标签:滚轮滚动读全 ----------
    def scan_sub_tab(self, tab, profile, seen):
        pyautogui, mss, Image, pytesseract = self._import_gui()
        self._log(f"--- 正在读「{tab}」页 ---")
        img = self.screenshot()
        if not self.click_text(tab, img):
            self._log(f"没找到「{tab}」子标签,跳过。")
            return 0
        time.sleep(1.0)
        # 回到顶部
        pyautogui.scroll(10)
        time.sleep(0.6)
        total_fixed = 0
        # 滚动读全:每次滚 3 格,直到连续两屏没有新动作出现
        no_new_rounds = 0
        for step in range(30):
            if self._stop:
                break
            before = len(seen)
            total_fixed += self.fix_one_screen(profile, seen)
            after = len(seen)
            if after == before:
                no_new_rounds += 1
            else:
                no_new_rounds = 0
            if no_new_rounds >= 2:
                break
            # 向下滚动
            w, h = pyautogui.size()
            pyautogui.moveTo(w // 2, h // 2)
            pyautogui.scroll(-3)
            time.sleep(0.7)
        # 回到顶部,方便下次
        pyautogui.scroll(10)
        time.sleep(0.5)
        self._log(f"「{tab}」读完,累计改了 {total_fixed} 个键位。")
        return total_fixed

    # ---------- 全程自动化 ----------
    def run_once(self, profile):
        if not self.is_valorant_running():
            self._log("无畏契约没在运行,请先打开游戏再点“立即改键”。")
            return False
        self._log("开始全自动改键,不用你动手...")
        self.open_settings()
        time.sleep(1)
        if not self.on_settings_screen():
            self._log("没进到设置界面,请先在游戏里按 Esc 打开设置再试。")
            return False
        seen = set()
        total = 0
        for tab in SUB_TABS:
            if self._stop:
                break
            total += self.scan_sub_tab(tab, profile, seen)
        self._log(f"全部读完,共改了 {total} 个键位,已看到 {len(seen)} 个动作。")
        missing = [a for a in profile if a not in seen]
        if missing:
            self._log("没找到这些动作,可能在别的页或名字不一样: " + "、".join(missing))
        self.close_settings()
        self._log("完成。")
        return True

    def watch_loop(self, profile, interval=20):
        self._log("AI 开始常驻监控,换号导致键位变了会自动改回去。")
        while not self._stop:
            try:
                if self.is_valorant_running() and self.on_settings_screen():
                    seen = set()
                    total = 0
                    for tab in SUB_TABS:
                        if self._stop:
                            break
                        total += self.scan_sub_tab(tab, profile, seen)
                    if total:
                        self._log(f"监控:已自动改好 {total} 个键位。")
                    self.close_settings()
                time.sleep(interval)
            except Exception as e:
                self._log(f"监控出错: {e}")
                time.sleep(5)
        self._log("AI 已停止监控。")

    def stop(self):
        self._stop = True


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("无畏契约 AI 自动改键 v2")
        self.geometry("500x600")
        self.resizable(False, False)
        self.profile = load_profile()
        self.engine = AIEngine(self._on_log)
        self.watch_thread = None
        self._build()

    def _build(self):
        ttk.Label(self, text="无畏契约 AI 自动改键",
                  font=("Microsoft YaHei", 16, "bold")).pack(pady=10)
        ttk.Label(self, text="双击即用,全程自动:打开设置 → 遍历 4 个子标签 → 滚轮读全键位 → 自动改好",
                  foreground="#666", wraplength=460, justify="center").pack()
        row = ttk.Frame(self)
        row.pack(pady=10)
        ttk.Button(row, text="立即全自动改键", command=self._run_once).pack(side="left", padx=5)
        self.watch_btn = ttk.Button(row, text="开始自动监控", command=self._toggle_watch)
        self.watch_btn.pack(side="left", padx=5)
        ttk.Button(row, text="保存方案", command=self._save).pack(side="left", padx=5)
        ttk.Label(self, text="用法:打开无畏契约后直接点“立即全自动改键”,全程不用你动手。\n“开始自动监控”后,换号导致键位变了会自动改回去。",
                  foreground="#666", justify="left").pack(pady=4)

        frm = ttk.LabelFrame(self, text="我的键位方案")
        frm.pack(fill="both", expand=True, padx=12, pady=6)
        self.entries = {}
        canvas = tk.Canvas(frm)
        scroll = ttk.Scrollbar(frm, orient="vertical", command=canvas.yview)
        inner = ttk.Frame(canvas)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scroll.set)
        canvas.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        for i, (action, key) in enumerate(self.profile.items()):
            ttk.Label(inner, text=action).grid(row=i, column=0, padx=8, pady=3, sticky="w")
            e = ttk.Entry(inner, width=14)
            e.insert(0, key)
            e.grid(row=i, column=1, padx=8, pady=3)
            self.entries[action] = e

        log_frm = ttk.LabelFrame(self, text="运行日志")
        log_frm.pack(fill="both", padx=12, pady=6)
        self.log_box = tk.Text(log_frm, height=7, state="disabled", font=("Consolas", 9))
        self.log_box.pack(fill="both", expand=True, padx=4, pady=4)

    def _on_log(self, line):
        def _append():
            self.log_box.configure(state="normal")
            self.log_box.insert("end", line + "\n")
            self.log_box.see("end")
            self.log_box.configure(state="disabled")
        self.after(0, _append)

    def _collect(self):
        return {a: e.get().strip() for a, e in self.entries.items() if e.get().strip()}

    def _save(self):
        self.profile = self._collect()
        save_profile(self.profile)
        messagebox.showinfo("已保存", "键位方案已保存。")

    def _run_once(self):
        self.profile = self._collect()
        save_profile(self.profile)
        threading.Thread(target=self.engine.run_once,
                         args=(self.profile,), daemon=True).start()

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
