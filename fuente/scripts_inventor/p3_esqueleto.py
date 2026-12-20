# Pieza 3: Esqueleto maestro multicuerpo + Derivar (Top-Down)
exec(open(r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\tools\shot.py", encoding="utf-8").read())
import time
MOD = r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\modelo"
E = enum; tg = app.TransientGeometry; to = app.TransientObjects
R = {}
# unidades mm en la base ya creada
for dd in app.Documents.VisibleDocuments:
    if dd.DocumentType == E('kPartDocumentObject'):
        dd.UnitsOfMeasure.LengthUnits = E('kMillimeterLengthUnits')
        if dd.FullFileName: dd.Save()

tpl = app.FileManager.GetTemplateFile(E('kPartDocumentObject'), E('kMetricSystemOfMeasure'), E('kDefault_DraftingStandard'))
d = app.Documents.Add(E('kPartDocumentObject'), tpl, True); cd = d.ComponentDefinition
d.UnitsOfMeasure.LengthUnits = E('kMillimeterLengthUnits')
up = cd.Parameters.UserParameters
for n, ex in [("Lc", "160 mm"), ("Hc", "110 mm"), ("Wc", "90 mm"), ("t_pared", "6 mm"), ("h_tapa", "20 mm")]:
    up.AddByExpression(n, ex, "mm")
for n in ["Lc", "Hc", "Wc", "t_pared", "h_tapa"]:
    cd.Parameters.Item(n).ExposedAsProperty = False
cd.Parameters.Item("Lc").IsKey = True; cd.Parameters.Item("Hc").IsKey = True

# Boceto de layout (planta) y cuerpos
sk = cd.Sketches.Add(cd.WorkPlanes.Item(3)); sk.Name = "Layout_Carcasa"
o = sk.AddByProjectingEntity(cd.WorkPoints.Item(1))
ents = sk.SketchLines.AddAsTwoPointCenteredRectangle(tg.CreatePoint2d(0, 0), tg.CreatePoint2d(8, 4.5))
ls = [ents.Item(i) for i in range(1, 5)]
hz = [l for l in ls if abs(l.StartSketchPoint.Geometry.Y - l.EndSketchPoint.Geometry.Y) < 1e-6]
vt = [l for l in ls if l not in hz]
dc = sk.DimensionConstraints
dm = dc.AddTwoPointDistance(hz[0].StartSketchPoint, hz[0].EndSketchPoint, E('kHorizontalDim'), tg.CreatePoint2d(0, 6)); dm.Parameter.Expression = "Lc"
dm = dc.AddTwoPointDistance(vt[0].StartSketchPoint, vt[0].EndSketchPoint, E('kVerticalDim'), tg.CreatePoint2d(10, 0)); dm.Parameter.Expression = "Wc"
# centro del rectángulo al origen
try:
    for e in ents:
        if e.Type == E('kSketchPointObject'):
            sk.GeometricConstraints.AddCoincident(e, o)
except Exception:
    pass

# Cuerpo 1: carcasa (nuevo sólido)
ed = cd.Features.ExtrudeFeatures.CreateExtrudeDefinition(sk.Profiles.AddForSolid(), E('kNewBodyOperation'))
ed.SetDistanceExtent("Hc - h_tapa", E('kPositiveExtentDirection'))
f1 = cd.Features.ExtrudeFeatures.Add(ed); f1.Name = "Cuerpo_Carcasa"
b1 = f1.SurfaceBodies.Item(1); b1.Name = "Carcasa"
# Cuerpo 2: tapa (nuevo sólido) desde plano desfasado
wp = cd.WorkPlanes.AddByPlaneAndOffset(cd.WorkPlanes.Item(3), "Hc - h_tapa"); wp.Name = "WP_Junta"
sk2 = cd.Sketches.Add(wp); sk2.Name = "Sk_Tapa"
for e in sk.SketchLines:
    sk2.AddByProjectingEntity(e)
ed = cd.Features.ExtrudeFeatures.CreateExtrudeDefinition(sk2.Profiles.AddForSolid(), E('kNewBodyOperation'))
ed.SetDistanceExtent("h_tapa", E('kPositiveExtentDirection'))
f2 = cd.Features.ExtrudeFeatures.Add(ed); f2.Name = "Cuerpo_Tapa"
b2 = f2.SurfaceBodies.Item(1); b2.Name = "Tapa"

# Vaciado de cada cuerpo (cara abierta en la junta)
def face_z(body, z, nz):
    for f in body.Faces:
        if f.SurfaceType == E('kPlaneSurface') and abs(abs(f.Geometry.Normal.Z) - 1) < 1e-6 and abs(f.PointOnFace.Z - z) < 1e-6:
            return f
zj = cd.Parameters.Item("Hc").ModelValue - cd.Parameters.Item("h_tapa").ModelValue
fc = to.CreateFaceCollection(); fc.Add(face_z(b1, zj, 1))
sd = cd.Features.ShellFeatures.CreateShellDefinition(fc, "t_pared", E('kInsideShellDirection'))
s1 = cd.Features.ShellFeatures.Add(sd); s1.Name = "Vaciado_Carcasa"
try:
    s1.SetAffectedBodies(to.CreateObjectCollection())
except Exception:
    pass
paint(d)
d.Update(); fit(); front(); tab("id_TabModel"); grab("03_01_esqueleto_multicuerpo")
view("03_02_multicuerpo_iso")
cmd("PartShellCmd", "03_03_dialogo_vaciado", wait=2)
d.SaveAs(MOD + r"\MR-000_Esqueleto.ipt", False)
R["bodies"] = [b.Name for b in cd.SurfaceBodies]
R["feats"] = [(f.Name, enum_name('HealthStatusEnum', f.HealthStatus)) for f in cd.Features]

# Crear componentes (diálogo) desde Administrar
tab("id_TabManage"); front(); grab("03_04_cinta_administrar_crear_componentes")

# ---- Pieza derivada: Tapa (solo el cuerpo "Tapa" del esqueleto)
d3 = app.Documents.Add(E('kPartDocumentObject'), tpl, True)
d3.UnitsOfMeasure.LengthUnits = E('kMillimeterLengthUnits')
dpd = d3.ComponentDefinition.ReferenceComponents.DerivedPartComponents.CreateDefinition(MOD + r"\MR-000_Esqueleto.ipt")
try:
    for i in range(1, dpd.Solids.Count + 1):
        s = dpd.Solids.Item(i)
        s.IncludeEntity = (s.ReferencedEntity.Name == "Tapa")
    for i in range(1, dpd.Parameters.Count + 1):
        p = dpd.Parameters.Item(i)
        p.IncludeEntity = p.ReferencedEntity.Name in ("Lc", "Wc", "h_tapa")
except Exception as ex:
    R["derive_opts"] = str(ex)[:100]
dpc = d3.ComponentDefinition.ReferenceComponents.DerivedPartComponents.Add(dpd)
d3.PropertySets.Item("Design Tracking Properties").Item("Part Number").Value = "MR-003"
d3.PropertySets.Item("Design Tracking Properties").Item("Description").Value = "TAPA CARCASA (derivada)"
paint(d3, ("Verde", "Green", "Amarillo"))
d3.Update(); fit(); front(); tab("id_TabModel"); grab("03_07_pieza_derivada_tapa")
d3.SaveAs(MOD + r"\MR-003_Tapa.ipt", False)
R["derived_params"] = [p.Name for p in d3.ComponentDefinition.Parameters]
result = R
