# Pieza 5: Chapa metálica - guarda (cara, pestañas, desarrollo, DXF) + transición por solevación
exec(open(r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\tools\shot.py", encoding="utf-8").read())
import time
MOD = r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\modelo"
E = enum; tg = app.TransientGeometry; to = app.TransientObjects; R = {}
SMG = "{9C464203-9BAE-11D3-8BAD-0060B0CE6BB4}"
tpl = app.FileManager.GetTemplateFile(E('kPartDocumentObject'), E('kMetricSystemOfMeasure'), E('kDefault_DraftingStandard'), SMG)
d = app.Documents.Add(E('kPartDocumentObject'), tpl, True)
d.SubType = SMG
cd = d.ComponentDefinition
d.UnitsOfMeasure.LengthUnits = E('kMillimeterLengthUnits')
d.SaveAs(MOD + r"\MR-004_Guarda.ipt", False)
front(); tab("id_TabSheetMetal"); grab("05_01_pestana_chapa")
cmd("SheetMetalStylesCmd", "05_02_valores_chapa", wait=2.5)

cd.UseSheetMetalStyleThickness = False
cd.Thickness.Expression = "2 mm"
smf = cd.Features

sk = cd.Sketches.Add(cd.WorkPlanes.Item(3)); sk.Name = "Sk_Cara"
sk.SketchLines.AddAsTwoPointCenteredRectangle(tg.CreatePoint2d(0, 0), tg.CreatePoint2d(9, 6))
cmd("SheetMetalFaceCmd", "05_03_dialogo_cara", wait=2)
try:
    fd = smf.FaceFeatures.CreateFaceFeatureDefinition(sk.Profiles.AddForSolid())
except Exception:
    fd = smf.FaceFeatures.CreateFaceFeatureDefinition; fd.Profile = sk.Profiles.AddForSolid()
face = smf.FaceFeatures.Add(fd); face.Name = "Cara_Base"
d.Save()

# Pestañas en 3 aristas superiores
body = cd.SurfaceBodies.Item(1)
top_z = max(v.Point.Z for v in body.Vertices)
ec = to.CreateEdgeCollection()
for e in body.Edges:
    a, b = e.StartVertex.Point, e.StopVertex.Point
    if abs(a.Z - top_z) < 1e-6 and abs(b.Z - top_z) < 1e-6:
        # aristas largas (y=±6) y una corta (x=+9)
        if (abs(a.Y - b.Y) < 1e-6 and abs(abs(a.Y) - 6) < 1e-6) or (abs(a.X - b.X) < 1e-6 and abs(a.X - 9) < 1e-6):
            ec.Add(e)
R["n_edges"] = ec.Count
cmd("SheetMetalFlangeCmd", "05_04_dialogo_pestana", wait=2)
try:
    fdf = smf.FlangeFeatures.CreateFlangeDefinition(ec, "90 deg", "40 mm")
    fl = smf.FlangeFeatures.Add(fdf); fl.Name = "Pestanas_40"
    R["flange"] = enum_name('HealthStatusEnum', fl.HealthStatus)
except Exception as ex:
    R["flange"] = str(ex)[:120]
d.Save()
cmd("SheetMetalCornerRoundCmd", "05_05_dialogo_redondeo_esquina", wait=2)
cmd("SheetMetalHemCmd", "05_06_dialogo_dobladillo", wait=2)
cmd("SheetMetalCutCmd", "05_07_dialogo_corte", wait=2)
cmd("SheetMetalPunchToolCmd", "05_08_dialogo_punzonado", wait=2)

fit(); front(); grab("05_09_guarda_3d"); view("05_10_guarda_iso")

# Desarrollo + DXF
try:
    if not cd.HasFlatPattern:
        cd.Unfold()
    else:
        cd.FlatPattern.Edit()
    time.sleep(1); fit(False); front(); grab("05_11_desarrollo")
    fp = cd.FlatPattern
    R["flat_mm"] = (round(fp.Length * 10, 1), round(fp.Width * 10, 1))
    dxf = MOD + r"\MR-004_Guarda_desarrollo.dxf"
    cd.DataIO.WriteDataToFile("FLAT PATTERN DXF?AcadVersion=2010&OuterProfileLayer=CONTORNO&InteriorProfilesLayer=INTERIOR&BendUpLayer=PLIEGUE_ARRIBA&BendDownLayer=PLIEGUE_ABAJO&InvisibleLayers=IV_TANGENT;IV_ROLL_TANGENT;IV_ROLL", dxf)
    R["dxf"] = dxf
    fp.ExitEdit()
except Exception as ex:
    R["flat"] = str(ex)[:150]
ps = d.PropertySets.Item("Design Tracking Properties")
ps.Item("Part Number").Value = "MR-004"; ps.Item("Description").Value = "GUARDA CHAPA 2 mm"
d.Save()

# ---- Transición por solevación (rectángulo -> círculo)
d2 = app.Documents.Add(E('kPartDocumentObject'), tpl, True); d2.SubType = SMG
cd2 = d2.ComponentDefinition; d2.UnitsOfMeasure.LengthUnits = E('kMillimeterLengthUnits')
d2.SaveAs(MOD + r"\MR-005_Transicion.ipt", False)
cd2.UseSheetMetalStyleThickness = False; cd2.Thickness.Expression = "1.5 mm"
s1 = cd2.Sketches.Add(cd2.WorkPlanes.Item(3)); s1.Name = "Sec_Rect"
s1.SketchLines.AddAsTwoPointCenteredRectangle(tg.CreatePoint2d(0, 0), tg.CreatePoint2d(5, 4))
w = cd2.WorkPlanes.AddByPlaneAndOffset(cd2.WorkPlanes.Item(3), "120 mm"); w.Visible = False
s2 = cd2.Sketches.Add(w); s2.Name = "Sec_Circ"
s2.SketchCircles.AddByCenterRadius(tg.CreatePoint2d(0, 0), 3)
cmd("SheetMetalLoftedFlangeCmd", "05_12_dialogo_pestana_solevada", wait=2)
try:
    lfd = cd2.Features.LoftedFlangeFeatures.CreateLoftedFlangeDefinition(s1.Profiles.AddForSurface(), s2.Profiles.AddForSurface())
    try:
        lfd.FacetControl = E('kChordToleranceFacetControl')
    except Exception:
        pass
    lf = cd2.Features.LoftedFlangeFeatures.Add(lfd); lf.Name = "Transicion_Solevada"
    R["lofted"] = enum_name('HealthStatusEnum', lf.HealthStatus)
except Exception as ex:
    R["lofted"] = str(ex)[:150]
d2.Save()
fit(); front(); grab("05_13_transicion_3d")
try:
    cd2.Unfold(); time.sleep(1); fit(False); front(); grab("05_14_transicion_desarrollo"); cd2.FlatPattern.ExitEdit()
except Exception as ex:
    R["unfold2"] = str(ex)[:100]
d2.Save()
R["missing"] = MISSING
result = R
