# Proyecto modelo - Pieza 1: Base paramétrica (soporte del reductor)
exec(open(r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\tools\shot.py", encoding="utf-8").read())
import time
MOD = r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\modelo"
E = enum
tg = app.TransientGeometry; to = app.TransientObjects
tpl = app.FileManager.GetTemplateFile(E('kPartDocumentObject'), E('kMetricSystemOfMeasure'), E('kDefault_DraftingStandard'))
d = app.Documents.Add(E('kPartDocumentObject'), tpl, True)
cd = d.ComponentDefinition
front(); tab("id_TabModel"); grab("01_01_pieza_nueva")

# --- Parámetros de usuario
up = cd.Parameters.UserParameters
for n, ex, u in [("L", "200 mm", "mm"), ("Anc", "120 mm", "mm"), ("esp", "12 mm", "mm"), ("mx", "20 mm", "mm"),
                 ("d_ag", "11 mm", "mm"), ("nag", "2 ul", "ul"), ("D_boss", "70 mm", "mm"), ("H_boss", "55 mm", "mm"),
                 ("d_eje", "35 mm", "mm"), ("r_f", "5 mm", "mm")]:
    up.AddByExpression(n, ex, u)
cd.Parameters.Item("D_boss").Comment = "Diámetro del alojamiento = 2*d_eje como mínimo"
cmd("AppParametersCmd", "01_02_dialogo_parametros", wait=2)

# --- Boceto base
xy = cd.WorkPlanes.Item(3)
sk = cd.Sketches.Add(xy); sk.Name = "Sk_Base"
o = sk.AddByProjectingEntity(cd.WorkPoints.Item(1))
Lc, Ac = 20.0, 12.0
ents = sk.SketchLines.AddAsTwoPointRectangle(tg.CreatePoint2d(-Lc/2, -Ac/2), tg.CreatePoint2d(Lc/2, Ac/2))
lines = [ents.Item(i) for i in range(1, 5)]
def mid(l):
    a, b = l.StartSketchPoint.Geometry, l.EndSketchPoint.Geometry
    return ((a.X + b.X) / 2, (a.Y + b.Y) / 2)
left = min(lines, key=lambda l: mid(l)[0]); right = max(lines, key=lambda l: mid(l)[0])
bot = min(lines, key=lambda l: mid(l)[1]); top = max(lines, key=lambda l: mid(l)[1])
dc = sk.DimensionConstraints
d1 = dc.AddTwoPointDistance(left.StartSketchPoint, right.StartSketchPoint, E('kHorizontalDim'), tg.CreatePoint2d(0, -8)); d1.Parameter.Expression = "L"
d2 = dc.AddTwoPointDistance(bot.StartSketchPoint, top.StartSketchPoint, E('kVerticalDim'), tg.CreatePoint2d(12, 0)); d2.Parameter.Expression = "Anc"
d3 = dc.AddTwoPointDistance(o, left.StartSketchPoint, E('kHorizontalDim'), tg.CreatePoint2d(-5, 8)); d3.Parameter.Expression = "L/2"
d4 = dc.AddTwoPointDistance(o, bot.StartSketchPoint, E('kVerticalDim'), tg.CreatePoint2d(-12, -3)); d4.Parameter.Expression = "Anc/2"
sk.Edit(); fit(False); time.sleep(0.5); front(); grab("01_03_boceto_restringido")
sk.ExitEdit()

# dialogo de extrusión con el boceto disponible
cmd("PartExtrudeCmd", "01_04_dialogo_extrusion", wait=2)
prof = sk.Profiles.AddForSolid()
ed = cd.Features.ExtrudeFeatures.CreateExtrudeDefinition(prof, E('kJoinOperation'))
ed.SetDistanceExtent("esp", E('kPositiveExtentDirection'))
ext = cd.Features.ExtrudeFeatures.Add(ed); ext.Name = "Ext_Placa"

def face_at(z, normal_z=1):
    for f in cd.SurfaceBodies.Item(1).Faces:
        if f.SurfaceType == E('kPlaneSurface'):
            n = f.Geometry.Normal; pt = f.PointOnFace
            if abs(n.Z - normal_z) < 1e-6 and abs(pt.Z - z) < 1e-6:
                return f

# --- Alojamiento (boss) + agujero del eje
top_face = face_at(1.2)
sk2 = cd.Sketches.Add(top_face); sk2.Name = "Sk_Boss"
o2 = sk2.AddByProjectingEntity(cd.WorkPoints.Item(1))
c = sk2.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(0, 0), 3.5)
sk2.GeometricConstraints.AddCoincident(c.CenterSketchPoint, o2)
dd = sk2.DimensionConstraints.AddDiameter(c, tg.CreatePoint2d(4, 4)); dd.Parameter.Expression = "D_boss"
ed = cd.Features.ExtrudeFeatures.CreateExtrudeDefinition(sk2.Profiles.AddForSolid(), E('kJoinOperation'))
ed.SetDistanceExtent("H_boss", E('kPositiveExtentDirection'))
boss = cd.Features.ExtrudeFeatures.Add(ed); boss.Name = "Ext_Alojamiento"

sk3 = cd.Sketches.Add(xy); sk3.Name = "Sk_Eje"
o3 = sk3.AddByProjectingEntity(cd.WorkPoints.Item(1))
c3 = sk3.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(0, 0), 1.75)
sk3.GeometricConstraints.AddCoincident(c3.CenterSketchPoint, o3)
dd = sk3.DimensionConstraints.AddDiameter(c3, tg.CreatePoint2d(3, 3)); dd.Parameter.Expression = "d_eje"
ed = cd.Features.ExtrudeFeatures.CreateExtrudeDefinition(sk3.Profiles.AddForSolid(), E('kCutOperation'))
ed.SetThroughAllExtent(E('kPositiveExtentDirection'))
cut = cd.Features.ExtrudeFeatures.Add(ed); cut.Name = "Corte_Eje"

# --- Agujero de fijación + patrón rectangular
top_face = face_at(1.2)
sk4 = cd.Sketches.Add(top_face); sk4.Name = "Sk_Agujeros"
o4 = sk4.AddByProjectingEntity(cd.WorkPoints.Item(1))
pt0 = o4.Geometry
spt = sk4.SketchPoints.Add(tg.CreatePoint2d(-8, -4), True)
# orientar por coordenadas de modelo
mp = sk4.SketchToModelSpace(spt.Geometry)
sx = -1 if mp.X > 0 else 1; sy = -1 if mp.Y > 0 else 1
if mp.X > 0 or mp.Y > 0:
    spt.MoveTo(tg.CreatePoint2d(-8 if mp.X < 0 else 8, -4 if mp.Y < 0 else 4))
a1 = sk4.DimensionConstraints.AddTwoPointDistance(o4, spt, E('kHorizontalDim'), tg.CreatePoint2d(-4, 0)); a1.Parameter.Expression = "L/2 - mx"
a2 = sk4.DimensionConstraints.AddTwoPointDistance(o4, spt, E('kVerticalDim'), tg.CreatePoint2d(0, -2)); a2.Parameter.Expression = "Anc/2 - mx"
cmd("PartHoleCmd", "01_05_dialogo_agujero", wait=2)
coll = to.CreateObjectCollection(); coll.Add(spt)
hp = cd.Features.HoleFeatures.CreateSketchPlacementDefinition(coll)
hole = cd.Features.HoleFeatures.AddDrilledByThroughAllExtent(hp, "11 mm", E('kPositiveExtentDirection'))
hole.Name = "Agujero_Fijacion"
try:
    hole.HoleDiameter.Expression = "d_ag"
except Exception:
    pass

hm = sk4.SketchToModelSpace(spt.Geometry)
cmd("PartRectangularPatternCmd", "01_06_dialogo_patron_rect", wait=2)
pc = to.CreateObjectCollection(); pc.Add(hole)
xa, ya = cd.WorkAxes.Item(1), cd.WorkAxes.Item(2)
rp = cd.Features.RectangularPatternFeatures.Add(pc, xa, hm.X < 0, "nag", "L - 2*mx", E('kDefault'), None, ya, hm.Y < 0, "nag", "Anc - 2*mx")
rp.Name = "Patron_Agujeros"

# --- Empalme en la base del alojamiento y chaflán en aristas verticales
ec = to.CreateEdgeCollection()
for e in cd.SurfaceBodies.Item(1).Edges:
    g = e.Geometry
    try:
        if e.GeometryType == E('kCircleCurve') and abs(g.Center.Z - 1.2) < 1e-6 and abs(g.Radius - 3.5) < 1e-6:
            ec.Add(e)
    except Exception:
        pass
cmd("PartFilletCmd", "01_07_dialogo_empalme", wait=2)
fl = cd.Features.FilletFeatures.AddSimple(ec, "r_f"); fl.Name = "Empalme_Alojamiento"
ch = to.CreateEdgeCollection()
for e in cd.SurfaceBodies.Item(1).Edges:
    if e.GeometryType == E('kLineSegmentCurve'):
        a, b = e.StartVertex.Point, e.StopVertex.Point
        if abs(a.X - b.X) < 1e-6 and abs(a.Y - b.Y) < 1e-6 and abs(abs(a.X) - 10) < 1e-6 and abs(abs(a.Y) - 6) < 1e-6:
            ch.Add(e)
cmd("PartChamferCmd", "01_08_dialogo_chaflan", wait=2)
cf = cd.Features.ChamferFeatures.AddUsingDistance(ch, "8 mm"); cf.Name = "Chaflan_Esquinas"

# --- Material e iProperties
try:
    d.ActiveMaterial = d.Materials.Item("Acero")
except Exception:
    for m in app.ActiveMaterialLibrary.MaterialAssets:
        if m.DisplayName.lower().startswith("acero"):
            d.ActiveMaterial = m; break
ps = d.PropertySets.Item("Design Tracking Properties")
ps.Item("Part Number").Value = "MR-001"; ps.Item("Description").Value = "BASE SOPORTE REDUCTOR"
ps.Item("Designer").Value = "Manual Inventor"
d.Update()
fit(); front(); grab("01_09_base_terminada"); view("01_10_base_iso")
d.SaveAs(MOD + r"\MR-001_Base.ipt", False)
result = {"feats": [(f.Name, E and f.HealthStatus) for f in cd.Features], "mat": d.ActiveMaterial.DisplayName,
          "masa_kg": cd.MassProperties.Mass}
