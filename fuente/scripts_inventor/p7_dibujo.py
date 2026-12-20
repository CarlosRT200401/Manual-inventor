# Dibujo 2D: vistas, sección, detalle, cotas, lista de piezas, globos, exportaciones
exec(open(r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\tools\shot.py", encoding="utf-8").read())
import time
MOD = r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\modelo"
E = enum; tg = app.TransientGeometry; to = app.TransientObjects; R = {}
P2 = tg.CreatePoint2d
try:
    tpl = app.FileManager.GetTemplateFile(E('kDrawingDocumentObject'), E('kMetricSystemOfMeasure'), E('kISO_DraftingStandard'))
except Exception:
    tpl = app.FileManager.GetTemplateFile(E('kDrawingDocumentObject'), E('kMetricSystemOfMeasure'))
R["tpl"] = tpl
dw = app.Documents.Add(E('kDrawingDocumentObject'), tpl, True)
dw.SaveAs(MOD + r"\MR-001_Base.idw", False)
sh = dw.ActiveSheet
try:
    sh.Size = E('kA3DrawingSheetSize')
except Exception:
    pass
R["sheet"] = (sh.Width, sh.Height)
base_doc = app.Documents.Open(MOD + r"\MR-001_Base.ipt", False)
W, H = sh.Width, sh.Height
v1 = sh.DrawingViews.AddBaseView(base_doc, P2(W * 0.25, H * 0.68), 0.5, E('kFrontViewOrientation'), E('kHiddenLineRemovedDrawingViewStyle'))
v1.Name = "Frontal"
v2 = sh.DrawingViews.AddProjectedView(v1, P2(W * 0.52, H * 0.68), E('kFromBaseDrawingViewStyle'))
v3 = sh.DrawingViews.AddProjectedView(v1, P2(W * 0.78, H * 0.80), E('kShadedDrawingViewStyle'))
dw.Save()
# Sección A-A: línea horizontal por el centro de la vista frontal
sk = v1.Sketches.Add(); sk.Edit()
c = v1.Center
pa = sk.SheetToSketchSpace(P2(c.X - v1.Width * 0.7, c.Y)); pb = sk.SheetToSketchSpace(P2(c.X + v1.Width * 0.7, c.Y))
sk.SketchLines.AddByTwoPoints(pa, pb); sk.ExitEdit()
try:
    v4 = sh.DrawingViews.AddSectionView(v1, sk, P2(W * 0.25, H * 0.30), E('kHiddenLineRemovedDrawingViewStyle'))
    R["section"] = v4.Name
except Exception as ex:
    R["section"] = str(ex)[:100]; v4 = None
dw.Save()
# Detalle del empalme en la sección
try:
    src = v4 if v4 is not None else v2
    cc = src.Center
    v5 = sh.DrawingViews.AddDetailView(src, P2(W * 0.55, H * 0.28), E('kFromBaseDrawingViewStyle'), True,
                                       P2(cc.X + src.Width * 0.18, cc.Y - src.Height * 0.25), 1.2, None, 1.5)
    R["detail"] = v5.Name
except Exception as ex:
    R["detail"] = str(ex)[:100]
dw.Save()
# Cotas del modelo (recuperar) en las vistas principales
try:
    n = 0
    for v in [v1] + ([v4] if v4 else []):
        r_ = sh.DrawingDimensions.GeneralDimensions.Retrieve(v)
        n += r_.Count if r_ else 0
    R["dims_recuperadas"] = n
except Exception as ex:
    R["dims"] = str(ex)[:100]
# Línea central / marcas de centro automáticas
try:
    sh.Centermarks  # noqa
    for v in [v1]:
        v.SetAutomatedCenterlineSettings()
except Exception:
    pass
dw.Save()
front(); app.ActiveView.Fit(); time.sleep(0.5); grab("08_01_plano_base_vistas")
tab("id_TabPlaceViews", "Drawing"); front(); grab("08_02_pestana_colocar_vistas")
cmd("DrawingBaseViewCmd", "08_03_dialogo_vista_base", wait=3)
tab("id_TabAnnotate", "Drawing"); front(); grab("08_04_pestana_anotar")
cmd("DrawingFeatureControlFrameCmd", "08_05_gdt_marco_control", wait=2)
cmd("DrawingDatumIdentifierSymbolCmd", "08_06_gdt_datum", wait=2)

# --- Hoja 2: ensamble con lista de piezas y globos
asm = app.Documents.Open(MOD + r"\MR-100_Reductor.iam", False)
try:
    bom = asm.ComponentDefinition.BOM
    bom.StructuredViewEnabled = True; bom.PartsOnlyViewEnabled = True
    asm.Save()
except Exception as ex:
    R["bom"] = str(ex)[:80]
sh2 = dw.Sheets.Add(E('kA3DrawingSheetSize'))
sh2.Activate()
va = sh2.DrawingViews.AddBaseView(asm, P2(sh2.Width * 0.35, sh2.Height * 0.5), 0.4, E('kIsoTopRightViewOrientation'), E('kShadedDrawingViewStyle'))
try:
    pl = sh2.PartsLists.Add(va, P2(sh2.Width - 1.0, sh2.Height - 1.0))
    R["partslist_rows"] = pl.PartsListRows.Count
except Exception as ex:
    R["partslist"] = str(ex)[:100]
# globos: uno por componente usando aristas visibles
try:
    nb = 0
    done = set()
    for curve in va.DrawingCurves:
        occ = curve.ModelGeometry.ContainingOccurrence if hasattr(curve.ModelGeometry, "ContainingOccurrence") else None
        key = occ.Name if occ is not None else None
        if key and key not in done:
            mp = curve.MidPoint if hasattr(curve, "MidPoint") else None
            if mp is None:
                continue
            lp = to.CreateObjectCollection()
            lp.Add(P2(mp.X + 3, mp.Y + 3))
            lp.Add(sh2.CreateGeometryIntent(curve, E('kCenterPointIntent')) if False else sh2.CreateGeometryIntent(curve))
            sh2.Balloons.Add(lp); done.add(key); nb += 1
    R["globos"] = nb
except Exception as ex:
    R["globos"] = str(ex)[:120]
dw.Save()
front(); app.ActiveView.Fit(); time.sleep(0.5); grab("08_07_plano_ensamble_lista_globos")
cmd("DrawingBalloonAllCmd", "08_08_dialogo_globos_auto", wait=2)
cmd("DrawingPartsListCmd", "08_09_dialogo_lista_piezas", wait=3)

# --- Exportaciones
def translator(guid):
    return app.ApplicationAddIns.ItemById(guid)
def export(doc, guid, path, opts=None):
    t = translator(guid)
    ctx = to.CreateTranslationContext(); ctx.Type = E('kFileBrowseIOMechanism')
    o = to.CreateNameValueMap(); med = to.CreateDataMedium(); med.FileName = path
    if t.HasSaveCopyAsOptions(doc, ctx, o) and opts:
        for k, v in opts.items():
            o.Value(k) if False else o.Add(k, v)
    t.SaveCopyAs(doc, ctx, o, med)
    return path
PDF = "{0AC6FD96-2F4D-42CE-8BE0-8AEA580399E4}"; STEP = "{90AF7F40-0C01-11D5-8E83-0010B541CD80}"
DWG = "{C24E3AC2-122E-11D5-8E91-0010B541CD80}"; DXF = "{C24E3AC4-122E-11D5-8E91-0010B541CD80}"
for name, fn in [("pdf", lambda: export(dw, PDF, MOD + r"\MR-001_Base.pdf", {"All_Color_AS_Black": 0, "Sheet_Range": E('kPrintAllSheets')})),
                 ("step_base", lambda: export(base_doc, STEP, MOD + r"\MR-001_Base.stp", {"ApplicationProtocolType": 3})),
                 ("step_asm", lambda: export(asm, STEP, MOD + r"\MR-100_Reductor.stp", {"ApplicationProtocolType": 3})),
                 ("dwg", lambda: export(dw, DWG, MOD + r"\MR-001_Base.dwg"))]:
    try:
        R[name] = fn()
    except Exception as ex:
        R[name] = "ERR " + str(ex)[:80]
R["missing"] = MISSING
result = R
