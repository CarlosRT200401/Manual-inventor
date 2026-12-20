# Ensamble: colocar, fijar, unión rotacional, restricciones, interferencias, estados de modelo
exec(open(r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\tools\shot.py", encoding="utf-8").read())
import time
MOD = r"C:\Users\CarlosRT\Documents\Github\ML y DL\Manual_Inventor\modelo"
E = enum; tg = app.TransientGeometry; to = app.TransientObjects; R = {}
for dd in list(app.Documents.VisibleDocuments):
    try: dd.Close(True)
    except Exception: pass
tpl = app.FileManager.GetTemplateFile(E('kAssemblyDocumentObject'), E('kMetricSystemOfMeasure'), E('kDefault_DraftingStandard'))
a = app.Documents.Add(E('kAssemblyDocumentObject'), tpl, True); acd = a.ComponentDefinition
a.UnitsOfMeasure.LengthUnits = E('kMillimeterLengthUnits')
a.SaveAs(MOD + r"\MR-100_Reductor.iam", False)
occs = acd.Occurrences
m = tg.CreateMatrix()
base = occs.Add(MOD + r"\MR-001_Base.ipt", m); base.Grounded = True
m2 = tg.CreateMatrix(); m2.SetTranslation(tg.CreateVector(25, 0, 5))
eje = occs.Add(MOD + r"\MR-002_Eje.ipt", m2)
m3 = tg.CreateMatrix(); m3.SetTranslation(tg.CreateVector(0, 25, 0))
tapa = occs.Add(MOD + r"\MR-003_Tapa.ipt", m3)
m4 = tg.CreateMatrix(); m4.SetTranslation(tg.CreateVector(0, -30, 0))
guarda = occs.Add(MOD + r"\MR-004_Guarda.ipt", m4)
a.Save()
fit(); front(); tab("id_AssemblyTab", "Assembly"); grab("06_01_componentes_colocados")

# --- Unión rotacional: arista del hombro del eje (r=17.5, x=45) con arista superior del agujero de la base
def circ_edge(occ, r, test):
    for e in occ.Definition.SurfaceBodies.Item(1).Edges:
        if e.GeometryType == E('kCircleCurve') and abs(e.Geometry.Radius - r) < 1e-4 and test(e.Geometry.Center):
            px = occ.CreateGeometryProxy(e)
            return px
ej_edge = circ_edge(eje, 1.75, lambda c: abs(c.X - 4.5) < 1e-4)
ba_edge = circ_edge(base, 1.75, lambda c: abs(c.Z - 6.7) < 1e-4)
try:
    gi1 = acd.CreateGeometryIntent(ej_edge, E('kCenterPointIntent'))
    gi2 = acd.CreateGeometryIntent(ba_edge, E('kCenterPointIntent'))
    jd = acd.Joints.CreateAssemblyJointDefinition(E('kRotationalJointType'), gi1, gi2)
    jd.FlipAlignmentDirection = False
    j = acd.Joints.Add(jd); j.Name = "Rotacional_Eje"
    R["joint"] = "ok"
except Exception as ex:
    R["joint"] = str(ex)[:120]
a.Update(); a.Save()

# --- Restricciones clásicas para la tapa: coincidir planos de origen (flush) con desfase
try:
    def wp(occ, i):
        return occ.CreateGeometryProxy(occ.Definition.WorkPlanes.Item(i))
    c1 = acd.Constraints.AddFlushConstraint(wp(tapa, 1), wp(base, 1), "0 mm"); c1.Name = "Ras_YZ_Tapa"
    c2 = acd.Constraints.AddFlushConstraint(wp(tapa, 2), wp(base, 2), "0 mm"); c2.Name = "Ras_XZ_Tapa"
    c3 = acd.Constraints.AddMateConstraint(wp(tapa, 3), wp(base, 3), "-200 mm"); c3.Name = "Desfase_Altura_Tapa"
    R["constraints"] = "ok"
except Exception as ex:
    R["constraints"] = str(ex)[:120]
try:
    c4 = acd.Constraints.AddFlushConstraint(wp(guarda, 1), wp(base, 1), "0 mm"); c4.Name = "Ras_Guarda_YZ"
    c5 = acd.Constraints.AddFlushConstraint(wp(guarda, 2), wp(base, 2), "0 mm"); c5.Name = "Ras_Guarda_XZ"
    c6 = acd.Constraints.AddMateConstraint(wp(guarda, 3), wp(base, 3), "-120 mm"); c6.Name = "Desfase_Guarda"
except Exception as ex:
    R["constraints_guarda"] = str(ex)[:120]
a.Update(); a.Save()
fit(); front(); grab("06_02_ensamble_restringido"); view("06_03_ensamble_iso")

# --- Interferencias
try:
    s1 = to.CreateObjectCollection()
    for o in acd.Occurrences: s1.Add(o)
    res = acd.AnalyzeInterference(s1)
    R["interferencias"] = res.Count
    R["vol_interf_cm3"] = [round(r.Volume, 3) for r in res]
except Exception as ex:
    R["interferencias"] = str(ex)[:100]

# --- Estado de modelo del ensamble: sin guarda
try:
    st = acd.ModelStates.Add("Sin_Guarda"); st.Activate()
    a2 = app.ActiveDocument
    for o in a2.ComponentDefinition.Occurrences:
        if "Guarda" in o.Name:
            o.Suppress()
    a2.Update(); fit(); front(); grab("06_04_estado_sin_guarda")
    a2.ComponentDefinition.ModelStates.Item(1).Activate()
    R["ms"] = "ok"
except Exception as ex:
    R["ms"] = str(ex)[:120]
a = app.ActiveDocument
a.Save()
# --- Vistas de diseño + representación
try:
    dv = a.ComponentDefinition.RepresentationsManager.DesignViewRepresentations.Add("Explosion_Visual")
    R["dv"] = dv.Name
    a.ComponentDefinition.RepresentationsManager.DesignViewRepresentations.Item(1).Activate()
except Exception as ex:
    R["dv"] = str(ex)[:80]
a.Save()
fit(); front(); grab("06_05_navegador_ensamble")
R["occs"] = [o.Name for o in a.ComponentDefinition.Occurrences]
R["missing"] = MISSING
result = R
