# Helper de capturas para el manual (se ejecuta dentro de execute_python de Inventor)
import ctypes, ctypes.wintypes as WT, zlib, struct, os, time
OUT = r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\img"
u32 = ctypes.windll.user32; g32 = ctypes.windll.gdi32
u32.SetProcessDPIAware()

def _png(path, w, h, raw):
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    rows = bytearray()
    stride = w * 4
    for y in range(h):
        rows.append(0)
        line = raw[y * stride:(y + 1) * stride]
        # BGRA -> RGB
        b = bytearray(w * 3)
        b[0::3] = line[2::4]; b[1::3] = line[1::4]; b[2::3] = line[0::4]
        rows += b
    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) \
        + chunk(b"IDAT", zlib.compress(bytes(rows), 6)) + chunk(b"IEND", b"")
    open(path, "wb").write(data)

def grab(name, hwnd=None, rect=None):
    """Captura la ventana principal de Inventor (con diálogos encima) a img/name.png"""
    if rect is None:
        r = WT.RECT(); u32.GetWindowRect(hwnd or app.MainFrameHWND, ctypes.byref(r))
        rect = (max(r.left, 0), max(r.top, 0), r.right, r.bottom)
    x, y, x2, y2 = rect; w, h = x2 - x, y2 - y
    sdc = u32.GetDC(0); mdc = g32.CreateCompatibleDC(sdc)
    bmp = g32.CreateCompatibleBitmap(sdc, w, h); g32.SelectObject(mdc, bmp)
    g32.BitBlt(mdc, 0, 0, w, h, sdc, x, y, 0x00CC0020 | 0x40000000)
    class BIH(ctypes.Structure):
        _fields_ = [("biSize", WT.DWORD), ("biWidth", WT.LONG), ("biHeight", WT.LONG), ("biPlanes", WT.WORD),
                    ("biBitCount", WT.WORD), ("biCompression", WT.DWORD), ("biSizeImage", WT.DWORD),
                    ("a", WT.LONG), ("b", WT.LONG), ("c", WT.DWORD), ("d", WT.DWORD)]
    bi = BIH(); bi.biSize = ctypes.sizeof(BIH); bi.biWidth = w; bi.biHeight = -h; bi.biPlanes = 1; bi.biBitCount = 32
    buf = ctypes.create_string_buffer(w * h * 4)
    g32.GetDIBits(mdc, bmp, 0, h, buf, ctypes.byref(bi), 0)
    g32.DeleteObject(bmp); g32.DeleteDC(mdc); u32.ReleaseDC(0, sdc)
    p = os.path.join(OUT, name + ".png"); _png(p, w, h, buf.raw); return p

def front():
    h = app.MainFrameHWND
    u32.ShowWindow(h, 3)  # maximizar
    u32.keybd_event(0x12, 0, 0, 0); u32.SetForegroundWindow(h); u32.keybd_event(0x12, 0, 2, 0)
    time.sleep(0.2)
    u32.keybd_event(0x1B, 0, 0, 0); u32.keybd_event(0x1B, 0, 2, 0)  # quita keytips del ALT
    time.sleep(0.3)

def tab(internal, ribbon=None):
    rb = app.UserInterfaceManager.ActiveEnvironment and app.UserInterfaceManager.Ribbons.Item(ribbon) if ribbon else None
    try:
        app.UserInterfaceManager.Ribbons.Item(ribbon or _rib()).RibbonTabs.Item(internal).Active = True
    except Exception:
        pass
    time.sleep(0.3)

def _rib():
    t = app.ActiveDocument.DocumentType
    return {12290: "Part", 12291: "Assembly", 12292: "Drawing"}.get(t, "Part")

def fit(iso=True):
    v = app.ActiveView
    if iso:
        c = v.Camera; c.ViewOrientationType = 10759  # kIsoTopRightViewOrientation
        c.Fit(); c.Apply()
    else:
        v.Fit()
    app.ActiveView.Update()

def view(name, w=1400, h=900):
    """Solo el área gráfica (sin UI) con fondo de Inventor"""
    p = os.path.join(OUT, name + ".png"); app.ActiveView.SaveAsBitmap(p, w, h); return p

def cmd(ctrl_name, shotname, wait=1.5):
    """Lanza un comando (abre su diálogo), captura la ventana y lo cancela."""
    front()
    try:
        app.CommandManager.ControlDefinitions.Item(ctrl_name).Execute2(False)
    except Exception as ex:
        MISSING.append(ctrl_name); return None
    time.sleep(wait)
    p = grab(shotname)
    for _ in range(2):
        u32.keybd_event(0x1B, 0, 0, 0); u32.keybd_event(0x1B, 0, 2, 0); time.sleep(0.6)
    time.sleep(1.0)
    return p

_APP_CACHE = {}
MISSING = []
def paint(doc, keys=("Azul", "Blue")):
    return None  # desactivado: provoca cierres de Inventor
    """Aplica un aspecto claro para que las capturas se lean bien."""
    try:
        libs = list(app.AssetLibraries)
    except Exception:
        try:
            import win32com.client as _wc
            libs = list(_wc.Dispatch(app._oleobj_).AssetLibraries)
        except Exception:
            return None
    for lib in libs:
        try:
            for a in lib.AppearanceAssets:
                if any(k.lower() in a.DisplayName.lower() for k in keys) and "brill" in a.DisplayName.lower():
                    loc = a.CopyTo(doc, True); doc.ActiveAppearance = loc; return a.DisplayName
        except Exception:
            pass
    return None
