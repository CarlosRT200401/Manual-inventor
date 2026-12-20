# Pieza 2: Eje escalonado (revolución, chavetero, chaflanes, rosca, Excel, estados de modelo, iLogic)
exec(open(r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\tools\shot.py", encoding="utf-8").read())
import time, os
MOD = r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\modelo"
E = enum; tg = app.TransientGeometry; to = app.TransientObjects
R = {}

# ---------- 1) Excel con parámetros compartidos
xls = MOD + r"\parametros_reductor.xlsx"
if not os.path.exists(xls):
    import win32com.client as wc
    xl = wc.DispatchEx("Excel.Application"); xl.Visible = False; xl.DisplayAlerts = False
    wb = xl.Workbooks.Add(); ws = wb.Worksheets(1)
    rows = [("d_eje", "35 mm", "Diametro asiento rodamiento"), ("L_eje", "180 mm", "Longitud total del eje"),
            ("d_pta", "25 mm", "Diametro de la punta (polea)")]
    for i, (n, v, c) in enumerate(rows, start=1):
        ws.Cells(i, 1).Value = n; ws.Cells(i, 2).Value = v; ws.Cells(i, 3).Value = c
    wb.SaveAs(xls, 51); wb.Close(False); xl.Quit()

tpl = app.FileManager.GetTemplateFile(E('kPartDocumentObject'), E('kMetricSystemOfMeasure'), E('kDefault_DraftingStandard'))
d = app.Documents.Add(E('kPartDocumentObject'), tpl, True); cd = d.ComponentDefinition
pt = cd.Parameters.ParameterTables.AddExcelTable(xls, "A2", True)
up = cd.Parameters.UserParameters
up.AddByExpression("L_pta", "45 mm", "mm"); up.AddByExpression("L_asiento", "70 mm", "mm")
up.AddByExpression("d_cola", "d_eje - 5 mm", "mm")
cmd("AppParametersCmd", "02_01_parametros_excel", wait=2)

# ---------- 2) Boceto de revolución (plano XY, eje = X)
sk = cd.Sketches.Add(cd.WorkPlanes.Item(3)); sk.Name = "Sk_Perfil_Eje"
L = 18.0; x1, x2 = 4.5, 11.5; r1, r2, r3 = 1.25, 1.75, 1.5
P = [(0, 0), (0, r1), (x1, r1), (x1, r2), (x2, r2), (x2, r3), (L, r3), (L, 0)]
pts = [tg.CreatePoint2d(x, y) for x, y in P]
ls = []
for i in range(len(pts)):
    a = pts[i] if i == 0 else ls[-1].EndSketchPoint
    b = pts[(i + 1) % len(pts)] if i + 1 < len(pts) else ls[0].StartSketchPoint
    ls.append(sk.SketchLines.AddByTwoPoints(a, b))
axis = ls[-1]  # línea en Y=0 (de (L,0) a (0,0))
axis.Construction = False
o = sk.AddByProjectingEntity(cd.WorkPoints.Item(1))
gc = sk.GeometricConstraints; dc = sk.DimensionConstraints
try:
    gc.AddCoincident(ls[0].StartSketchPoint, o)
except Exception:
    ls[0].StartSketchPoint.Merge(o) if False else None
gc.AddHorizontal(axis)
for i, l in enumerate(ls[:-1]):
    try:
        (gc.AddVertical if i % 2 == 0 else gc.AddHorizontal)(l)
    except Exception:
        pass
def dim(p1, p2, ori, txt, expr):
    dm = dc.AddTwoPointDistance(p1, p2, E(ori), tg.CreatePoint2d(*txt)); dm.Parameter.Expression = expr
dim(ls[0].StartSketchPoint, ls[1].StartSketchPoint, 'kVerticalDim', (-1.5, 0.6), "d_pta/2")
dim(ls[0].StartSketchPoint, ls[3].StartSketchPoint, 'kVerticalDim', (6, 3), "d_eje/2")
dim(ls[0].StartSketchPoint, ls[5].StartSketchPoint, 'kVerticalDim', (16, 2.5), "d_cola/2")
dim(ls[0].StartSketchPoint, ls[2].StartSketchPoint, 'kHorizontalDim', (2, -1.5), "L_pta")
dim(ls[2].StartSketchPoint, ls[4].StartSketchPoint, 'kHorizontalDim', (8, -2.0), "L_asiento")
dim(ls[0].StartSketchPoint, ls[6].StartSketchPoint, 'kHorizontalDim', (9, -3.0), "L_eje")
sk.Edit(); fit(False); front(); grab("02_02_boceto_revolucion"); sk.ExitEdit()
cmd("PartRevolveCmd", "02_03_dialogo_revolucion", wait=2)
rv = cd.Features.RevolveFeatures.AddFull(sk.Profiles.AddForSolid(), axis, E('kJoinOperation')); rv.Name = "Rev_Eje"

# ---------- 3) Chavetero (plano de trabajo desfasado)
wpxz = cd.WorkPlanes.Item(2)
wp = cd.WorkPlanes.AddByPlaneAndOffset(wpxz, "d_pta/2"); wp.Name = "WP_Chavetero"; wp.Visible = False
sk2 = cd.Sketches.Add(wp); sk2.Name = "Sk_Chavetero"
rect = sk2.SketchLines.AddAsTwoPointRectangle(sk2.ModelToSketchSpace(tg.CreatePoint(0.8, 0, 0.4)),
                                              sk2.ModelToSketchSpace(tg.CreatePoint(3.8, 0, -0.4)))
ed = cd.Features.ExtrudeFeatures.CreateExtrudeDefinition(sk2.Profiles.AddForSolid(), E('kCutOperation'))
ed.SetDistanceExtent("4 mm", E('kNegativeExtentDirection'))
kw = cd.Features.ExtrudeFeatures.Add(ed); kw.Name = "Chavetero_8x4"
if cd.SurfaceBodies.Item(1).Volume(0.001) > 0 and kw.HealthStatus != E('kUpToDateHealth'):
    kw.Delete(True, True, True)
    ed = cd.Features.ExtrudeFeatures.CreateExtrudeDefinition(sk2.Profiles.AddForSolid(), E('kCutOperation'))
    ed.SetDistanceExtent("4 mm", E('kPositiveExtentDirection')); kw = cd.Features.ExtrudeFeatures.Add(ed); kw.Name = "Chavetero_8x4"

# ---------- 4) Chaflanes de extremos
ec = to.CreateEdgeCollection()
for e in cd.SurfaceBodies.Item(1).Edges:
    if e.GeometryType == E('kCircleCurve'):
        cx = e.Geometry.Center.X
        if abs(cx) < 1e-6 or abs(cx - L) < 1e-6:
            ec.Add(e)
ch = cd.Features.ChamferFeatures.AddUsingDistance(ec, "1 mm", False, False, False); ch.Name = "Chaflan_1x45"

# ---------- 5) Rosca cosmética en la punta (si la API lo permite)
try:
    cyl = [f for f in cd.SurfaceBodies.Item(1).Faces if f.SurfaceType == E('kCylinderSurface') and abs(f.Geometry.Radius - r3) < 1e-4][0]
    cmd("PartThreadCmd", "02_04_dialogo_rosca", wait=2)
    ti = cd.Features.ThreadFeatures.CreateStandardThreadInfo(False, True, "ISO Metric profile", "M30x2", "6g")
    th = cd.Features.ThreadFeatures.Add(cyl, cyl.Edges.Item(1), ti, False, True, "20 mm", "0 mm"); th.Name = "Rosca_M30x2"
    R["rosca"] = "ok"
except Exception as ex:
    R["rosca"] = str(ex)[:120]

# ---------- 6) Material, iProperties, aspecto
try:
    d.ActiveMaterial = d.Materials.Item("Acero")
except Exception:
    pass
ps = d.PropertySets.Item("Design Tracking Properties")
ps.Item("Part Number").Value = "MR-002"; ps.Item("Description").Value = "EJE DE SALIDA"
paint(d, ("Acero", "Steel"))
fit(); front(); grab("02_05_eje_terminado"); view("02_06_eje_iso")

# ---------- 7) Estados de modelo
try:
    ms = cd.ModelStates
    st = ms.Add("Eje_Largo_250"); st.Activate()
    cd.Parameters.Item("L_eje").Expression = "250 mm"
    d.Update()
    fit(); front(); grab("02_07_estado_modelo_largo")
    ms.Item(1).Activate(); d.Update()
    R["model_states"] = [m.Name for m in ms]
except Exception as ex:
    R["model_states"] = str(ex)[:150]

# ---------- 8) Regla iLogic
try:
    il = app.ApplicationAddIns.ItemById("{3BDD8D79-2179-4B11-8A5A-257B1C0263AC}").Automation
    rule = '''' Regla: Dimensionar_Eje (se ejecuta al cambiar parametros)
If d_eje >= 40 Then
    d_pta = d_eje - 10
Else
    d_pta = d_eje - 10
End If
L_asiento = Max(60, d_eje * 2)
iProperties.Value("Project", "Description") = "EJE Ø" & d_eje & " x " & L_eje & " mm"
iProperties.Value("Project", "Stock Number") = "SAE1045-Ø" & Ceil(d_eje + 5)
iLogicVb.UpdateWhenDone = True
'''
    il.AddRule(d, "Dimensionar_Eje", rule)
    R["ilogic"] = "ok"
except Exception as ex:
    R["ilogic"] = str(ex)[:150]

d.SaveAs(MOD + r"\MR-002_Eje.ipt", False)
d.Update()
R["feats"] = [(f.Name, enum_name('HealthStatusEnum', f.HealthStatus)) for f in cd.Features]
R["desc"] = ps.Item("Description").Value
result = R
