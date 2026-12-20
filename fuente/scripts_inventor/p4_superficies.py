# Pieza 4: Superficies (Loft superficie, Patch, Stitch, Sweep con G1/G2, análisis, Forma libre)
exec(open(r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\tools\shot.py", encoding="utf-8").read())
import time
MOD = r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\modelo"
E = enum; tg = app.TransientGeometry; to = app.TransientObjects; R = {}
tpl = app.FileManager.GetTemplateFile(E('kPartDocumentObject'), E('kMetricSystemOfMeasure'), E('kDefault_DraftingStandard'))
d = app.Documents.Add(E('kPartDocumentObject'), tpl, True); cd = d.ComponentDefinition
d.UnitsOfMeasure.LengthUnits = E('kMillimeterLengthUnits')
F = cd.Features
d.SaveAs(MOD + r"\MR-010_Superficies.ipt", False)

# --- secciones de la tolva (rectángulo -> círculo)
sk1 = cd.Sketches.Add(cd.WorkPlanes.Item(3)); sk1.Name = "Sec_Rect"
sk1.SketchLines.AddAsTwoPointCenteredRectangle(tg.CreatePoint2d(0, 0), tg.CreatePoint2d(4, 3))
wp = cd.WorkPlanes.AddByPlaneAndOffset(cd.WorkPlanes.Item(3), "100 mm"); wp.Name = "WP_Sup"; wp.Visible = False
sk2 = cd.Sketches.Add(wp); sk2.Name = "Sec_Circ"
sk2.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(0, 0), 2.5)

# Solevación como SUPERFICIE
sec = to.CreateObjectCollection(); sec.Add(sk1.Profiles.AddForSurface()); sec.Add(sk2.Profiles.AddForSurface())
ld = F.LoftFeatures.CreateLoftDefinition(sec, E('kSurfaceOperation'))
loft = F.LoftFeatures.Add(ld); loft.Name = "Solevacion_Superficie"
fit(); front(); tab("id_TabModel"); grab("04_01_solevacion_superficie")
d.Save(); cmd("PartLoftCmd", "04_02_dialogo_solevacion", wait=2)

# Parche de contorno (cerrar extremos)
try:
    for i, skx in enumerate([sk1, sk2]):
        bpd = F.BoundaryPatchFeatures.CreateBoundaryPatchDefinition()
        bpd.BoundaryPatchLoops.Add(skx.Profiles.AddForSurface())
        bp = F.BoundaryPatchFeatures.Add(bpd); bp.Name = "Parche_%d" % (i + 1)
    R["patch"] = "ok"
except Exception as ex:
    R["patch"] = str(ex)[:100]
cmd("PartBoundarypatchCmd", "04_03_dialogo_parche", wait=2)

# Coser -> sólido
try:
    ws = to.CreateObjectCollection()
    for w in cd.WorkSurfaces:
        ws.Add(w)
    kn = F.KnitFeatures.Add(ws, "0.0010 mm", False); kn.Name = "Coser_a_Solido"
    R["stitch"] = "ok"
except Exception as ex:
    R["stitch"] = str(ex)[:100]
d.Save(); cmd("PartStitchSurfaceCmd", "04_04_dialogo_coser", wait=2)
fit(); front(); grab("04_05_solido_cosido")
R["bodies"] = [(b.Name, b.IsSolid) for b in cd.SurfaceBodies]

# --- Trayectoria con continuidad G1 (tangente) y G2 (suave) para barrido
sk3 = cd.Sketches.Add(cd.WorkPlanes.Item(2)); sk3.Name = "Trayectoria_G2"
l1 = sk3.SketchLines.AddByTwoPoints(tg.CreatePoint2d(6, 0), tg.CreatePoint2d(10, 0))
pts = to.CreateObjectCollection()
pts.Add(l1.EndSketchPoint); pts.Add(tg.CreatePoint2d(14, -3)); pts.Add(tg.CreatePoint2d(16, -8))
spl = sk3.SketchSplines.Add(pts)
l2 = sk3.SketchLines.AddByTwoPoints(spl.EndSketchPoint, tg.CreatePoint2d(16, -14))
gc = sk3.GeometricConstraints
try:
    gc.AddSmooth(spl, l1); gc.AddSmooth(spl, l2); R["g2"] = "Smooth (G2) aplicado"
except Exception as ex:
    gc.AddTangent(spl, l1); gc.AddTangent(spl, l2); R["g2"] = "solo tangente G1: " + str(ex)[:60]
sk3.Edit(); fit(False); front(); grab("04_06_trayectoria_g2"); sk3.ExitEdit()
# perfil circular perpendicular al inicio de la trayectoria
wpp = cd.WorkPlanes.AddByNormalToCurve(l1, l1.StartSketchPoint); wpp.Visible = False
sk4 = cd.Sketches.Add(wpp); sk4.Name = "Perfil_Barrido"
c = sk4.SketchCircles.AddByCenterRadius(sk4.ModelToSketchSpace(tg.CreatePoint(6, 0, 0)), 1.0)
try:
    path = F.CreatePath(l1)
    sd = F.SweepFeatures.CreateSweepDefinition(E('kPathSweepType'), sk4.Profiles.AddForSolid(), path, E('kNewBodyOperation'))
    sw = F.SweepFeatures.Add(sd); sw.Name = "Barrido_Mango"
    R["sweep"] = enum_name('HealthStatusEnum', sw.HealthStatus)
except Exception as ex:
    R["sweep"] = str(ex)[:120]
d.Save(); cmd("PartSweepCmd", "04_07_dialogo_barrido", wait=2)
paint(d)
fit(); front(); grab("04_08_superficies_resultado"); view("04_09_superficies_iso")

# --- Análisis de superficie
cmd("AppZebraAnalysisCmd", "04_10_dialogo_cebra", wait=2)
cmd("AppCurvatureAnalysisCmd", "04_11_dialogo_curvatura", wait=2)
cmd("PartSculptCmd", "04_12_dialogo_esculpir", wait=2)
cmd("PartThickenCmd", "04_13_dialogo_engrosar", wait=2)
d.Save()

# --- Forma libre (T-Splines): pestaña y comando caja
tab("id_TabTSpline"); front(); grab("04_14_pestana_forma_libre")
cmd("TSplineCreateBoxCmd", "04_15_forma_libre_caja", wait=2.5)
R["feats"] = [(f.Name, enum_name('HealthStatusEnum', f.HealthStatus)) for f in F]
result = R
