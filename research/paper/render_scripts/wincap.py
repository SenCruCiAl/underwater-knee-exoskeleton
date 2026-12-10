"""Window-only capture of this process's MuJoCo viewer window (Win32 PrintWindow, PW_RENDERFULLCONTENT).
Never captures the screen: PrintWindow asks the window itself (via DWM) to draw into our bitmap."""
import ctypes
import os
from ctypes import wintypes

import numpy as np

user32, gdi32, dwmapi = ctypes.windll.user32, ctypes.windll.gdi32, ctypes.windll.dwmapi
H = ctypes.c_void_p
for f, res, args in ((user32.GetWindowDC, H, [H]), (user32.ReleaseDC, ctypes.c_int, [H, H]),
                     (gdi32.CreateCompatibleDC, H, [H]), (gdi32.CreateCompatibleBitmap, H, [H, ctypes.c_int, ctypes.c_int]),
                     (gdi32.SelectObject, H, [H, H]), (gdi32.DeleteObject, ctypes.c_int, [H]),
                     (gdi32.DeleteDC, ctypes.c_int, [H]), (user32.PrintWindow, ctypes.c_int, [H, H, ctypes.c_uint]),
                     (gdi32.GetDIBits, ctypes.c_int, [H, H, ctypes.c_uint, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint]),
                     (user32.GetWindowRect, ctypes.c_int, [H, ctypes.c_void_p]),
                     (user32.GetWindowThreadProcessId, wintypes.DWORD, [H, ctypes.c_void_p]),
                     (user32.SetWindowPos, ctypes.c_int, [H, H, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint]),
                     (user32.GetForegroundWindow, H, []), (user32.SetForegroundWindow, ctypes.c_int, [H]),
                     (user32.GetWindowTextLengthW, ctypes.c_int, [H]), (user32.IsWindowVisible, ctypes.c_int, [H]),
                     (user32.GetWindowTextW, ctypes.c_int, [H, ctypes.c_wchar_p, ctypes.c_int]),
                     (dwmapi.DwmGetWindowAttribute, ctypes.c_long, [H, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD])):
    f.restype, f.argtypes = res, args


def dpi_aware():
    try:
        user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))      # per-monitor v2: physical pixels
    except Exception:
        pass


def own_window(prefix="MuJoCo"):
    """Top-level visible window of THIS process whose title starts with prefix (the viewer)."""
    hits, pid = [], os.getpid()

    @ctypes.WINFUNCTYPE(ctypes.c_bool, H, H)
    def cb(hwnd, _):
        p = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(p))
        n = user32.GetWindowTextLengthW(hwnd)
        if p.value == pid and n and user32.IsWindowVisible(hwnd):
            buf = ctypes.create_unicode_buffer(n + 1)
            user32.GetWindowTextW(hwnd, buf, n + 1)
            if buf.value.startswith(prefix):
                hits.append((hwnd, buf.value))
        return True

    user32.EnumWindows(cb, None)
    return hits[0] if hits else (None, None)


def place(hwnd, x, y, w, h):
    user32.SetWindowPos(hwnd, None, x, y, w, h, 0x0004 | 0x0010)        # SWP_NOZORDER | SWP_NOACTIVATE


def capture(hwnd):
    """RGB array of the window (title bar included, invisible resize border cropped)."""
    r = wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(r))
    w, h = r.right - r.left, r.bottom - r.top
    wdc = user32.GetWindowDC(hwnd)
    mdc = gdi32.CreateCompatibleDC(wdc)
    bmp = gdi32.CreateCompatibleBitmap(wdc, w, h)
    gdi32.SelectObject(mdc, bmp)
    ok = user32.PrintWindow(hwnd, mdc, 2)                               # PW_RENDERFULLCONTENT
    bi = (ctypes.c_uint32 * 10)(40, w, (-h) & 0xFFFFFFFF, 1 | (32 << 16), 0, 0, 0, 0, 0, 0)   # top-down 32 bpp
    buf = (ctypes.c_ubyte * (w * h * 4))()
    gdi32.GetDIBits(mdc, bmp, 0, h, buf, bi, 0)
    gdi32.DeleteObject(bmp)
    gdi32.DeleteDC(mdc)
    user32.ReleaseDC(hwnd, wdc)
    img = np.frombuffer(buf, np.uint8).reshape(h, w, 4)[:, :, 2::-1].copy()
    e = wintypes.RECT()
    if dwmapi.DwmGetWindowAttribute(hwnd, 9, ctypes.byref(e), ctypes.sizeof(e)) == 0:   # DWMWA_EXTENDED_FRAME_BOUNDS
        img = img[e.top - r.top:e.bottom - r.top, e.left - r.left:e.right - r.left]
    return bool(ok), img


def looks_valid(img):
    """Not black / blank: enough brightness and detail, and few pure-black pixels."""
    g = img.astype(float).mean(axis=2)
    return g.mean() > 20 and g.std() > 12 and (g < 4).mean() < 0.25
