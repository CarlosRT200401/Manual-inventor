# Inventor 2024, paso a paso con un proyecto real

<p align="center"><img src="img/06_02_ensamble_restringido.jpg" width="820" alt="Ensamble del proyecto modelo"></p>

Cada herramienta explicada sobre el mismo proyecto modelo: un soporte de reductor con base, eje, carcasa, guarda de chapa, bastidor, plano y análisis. Sigue el índice o salta directo a lo que necesitas hacer hoy.

**15** módulos · **100+** capturas reales · **200+** opciones explicadas · **12** archivos del proyecto

> [!TIP]
> **¿Prefieres la versión web?** Descarga el repositorio y abre `index.html`, o actívala con GitHub Pages (Settings › Pages › Deploy from a branch › main / root). Tiene barra de navegación fija, imágenes que se amplían al hacer clic y botón para copiar el código.

## 📚 Índice

| # | Módulo | Qué aprendes |
|---|---|---|
| – | [Ruta de aprendizaje: de novato a maestro](docs/00_ruta.md) | Inventor es un programa de diseño mecánico 3D paramétrico: dibujas piezas en 3D a partir de bocetos con medidas, las unes en ensambles que se mueven como la máquina real, sacas planos para el taller y compruebas por simulación si van a aguantar. |
| 0 | [Preparación: antes de dibujar la primera línea](docs/01_preparacion.md) | Antes de modelar hay que saber moverse por la pantalla y dejar el programa bien configurado. |
| 1 | [Modelado de piezas de nivel avanzado](docs/02_piezas.md) | Una pieza (.ipt) se construye siempre igual: boceto 2D con medidas, luego una operación que lo convierte en sólido (extrusión, revolución, barrido...) y después operaciones que lo modifican (agujeros, empalmes, patrones, vaciados). |
| 2 | [Chapa, estructuras, tuberías y Design Accelerator](docs/03_especiales.md) | Inventor tiene entornos especializados que hacen en minutos lo que a mano llevaría horas. |
| 3 | [Ensambles complejos y rendimiento](docs/04_ensambles.md) | Un ensamble (.iam) junta piezas y define cómo se tocan y cómo se mueven entre sí, igual que en la máquina real. |
| 4 | [Automatización y estandarización](docs/05_automatizacion.md) | Automatizar es enseñarle a Inventor a tomar decisiones de diseño por ti. |
| 5 | [Documentación técnica 2D y manufactura](docs/06_dibujo.md) | El plano es lo que se entrega al taller. |
| 6 | [Gestión de datos y colaboración](docs/07_datos.md) | Cuando un proyecto crece aparecen problemas que no son de modelado: piezas que "no se encuentran", archivos copiados que apuntan al original, varias personas editando lo mismo, versiones que se pierden. |
| 7 | [Fundamentos y preparación de la geometría para FEA](docs/08_fea-fund.md) | El análisis por elementos finitos (FEA) responde a la pregunta "¿esta pieza aguanta?" antes de fabricarla. |
| 8 | [Análisis estático estructural (Análisis de tensión)](docs/09_tension.md) | Análisis de tensión es el FEA que viene con Inventor. |
| 9 | [Mallado avanzado y validación numérica](docs/10_malla.md) | El resultado de un FEA solo es tan bueno como su malla. |
| 10 | [Análisis avanzados con Inventor Nastran](docs/11_nastran.md) | Inventor Nastran es el solucionador profesional de Autodesk (el mismo núcleo que se usa en aeronáutica). |
| 11 | [Simulación dinámica y acoplamiento de cargas](docs/12_dinamica.md) | La Simulación dinámica convierte el ensamble en un mecanismo real: con masas, inercias, motores, muelles, fricción y gravedad. |
| 12 | [Optimización paramétrica y de forma](docs/13_optimizacion.md) | Optimizar es dejar que el ordenador busque la mejor pieza. |
| 13 | [Diseño generativo y estructuras avanzadas (Inventor → Fusion)](docs/14_generativo.md) | El diseño generativo es el paso siguiente a la optimización topológica: en lugar de pedir "quita material de este bloque", le dices al programa qué debe conectar, qué espacio no puede ocupar, qué cargas soporta y cómo se fabricará, y la nube calcula decenas de soluciones distintas con varios materiales y procesos (impresión 3D, fresado de 3 y 5 ejes, fundición, corte 2D). |
| 14 | [Post-procesamiento y validación de resultados](docs/15_post.md) | Calcular es fácil; creerse el resultado es lo difícil. |
| 15 | [Tecnologías nuevas y hacia dónde va el diseño mecánico](docs/16_nuevas.md) | Entender qué son el diseño generativo, la optimización topológica, las estructuras reticulares (lattice), la simulación en la nube y en tiempo real, la simulación sin malla, la IA aplicada al CAD, la automatización con la API y el gemelo digital, y decidir cuándo vale la pena usarlas en tus proyectos. |
| – | [Anexos](docs/17_anexos.md) | Errores reales encontrados al construir el proyecto (y cómo evitarlos), Atajos por defecto y glosario español / inglés |

## 🔎 Índice detallado

<details><summary><b>Ruta de aprendizaje: de novato a maestro</b></summary>

- [Cómo leer este manual](docs/00_ruta.md#r-leer)
- [Los cinco niveles](docs/00_ruta.md#r-niveles)

</details>

<details><summary><b>0. Preparación: antes de dibujar la primera línea</b></summary>

- [La ventana de Inventor, zona por zona](docs/01_preparacion.md#p-interfaz)
- [Proyecto modelo y lista de archivos](docs/01_preparacion.md#p-proyecto)
- [Archivo de proyecto (.ipj)](docs/01_preparacion.md#p-ipj)
- [Opciones de aplicación, opciones del documento y unidades](docs/01_preparacion.md#p-opciones)
- [Plantillas y estilos corporativos (.ipt, .iam, .idw/.dwg)](docs/01_preparacion.md#p-plantillas)

</details>

<details><summary><b>1. Modelado de piezas de nivel avanzado</b></summary>

- [Estrategia paramétrica e intención de diseño](docs/02_piezas.md#m-intencion)
- [Parámetros de usuario y ecuaciones `probado`](docs/02_piezas.md#m-parametros)
- [Boceto totalmente restringido `probado`](docs/02_piezas.md#m-boceto)
- [Extrusión, agujero, patrón, empalme y chaflán `probado`](docs/02_piezas.md#m-operaciones)
- [Material e iProperties `probado`](docs/02_piezas.md#m-material)
- [Revolución, chavetero y rosca: el eje `probado`](docs/02_piezas.md#m-revolucion)
- [Vincular parámetros con Excel `probado`](docs/02_piezas.md#m-excel)
- [Estados de modelo `probado`](docs/02_piezas.md#m-estados)
- [Multicuerpo y Crear componentes `probado`](docs/02_piezas.md#m-multicuerpo)
- [Derivar y esqueletos maestros `probado`](docs/02_piezas.md#m-derivar)
- [Superficies: solevación, parche y coser `probado`](docs/02_piezas.md#m-superficies)
- [Continuidad tangente (G1), de curvatura (G2) y barrido `probado`](docs/02_piezas.md#m-continuidad)
- [Análisis de cebra, curvatura y ángulo de salida `probado`](docs/02_piezas.md#m-analisis)
- [Forma libre (T-Splines)](docs/02_piezas.md#m-formalibre)

</details>

<details><summary><b>2. Chapa, estructuras, tuberías y Design Accelerator</b></summary>

- [Chapa metálica: reglas, factor K y alivios `probado`](docs/03_especiales.md#c-reglas)
- [Cara, pestaña, redondeo de esquina y dobladillo `probado`](docs/03_especiales.md#c-operaciones)
- [Desarrollo (Flat Pattern) y exportación a DXF `probado`](docs/03_especiales.md#c-desarrollo)
- [Transición por pestaña solevada](docs/03_especiales.md#c-solevada)
- [Generador de estructuras (Frame Generator) `probado`](docs/03_especiales.md#e-frame)
- [Tubos y tuberías, cable y arnés](docs/03_especiales.md#e-tuberias)
- [Design Accelerator `probado`](docs/03_especiales.md#e-da)
- [Centro de contenido `probado`](docs/03_especiales.md#e-cc)

</details>

<details><summary><b>3. Ensambles complejos y rendimiento</b></summary>

- [Colocar y fijar componentes `probado`](docs/04_ensambles.md#a-colocar)
- [Uniones (Joints) `probado`](docs/04_ensambles.md#a-uniones)
- [Restricciones: estándar, movimiento, transicional y conducir `probado`](docs/04_ensambles.md#a-restricciones)
- [Diagnóstico de restricciones en conflicto `probado`](docs/04_ensambles.md#a-conflictos)
- [Diseño Top-Down con pieza maestra y piezas adaptativas](docs/04_ensambles.md#a-topdown)
- [Estados de modelo y vistas de diseño `probado`](docs/04_ensambles.md#a-estados)
- [Interferencias y gestión de grandes ensambles `probado`](docs/04_ensambles.md#a-grandes)
- [Lista de materiales (BOM) `probado`](docs/04_ensambles.md#a-bom)
- [Presentaciones (.ipn): despieces y animaciones de montaje](docs/04_ensambles.md#a-presentacion)

</details>

<details><summary><b>4. Automatización y estandarización</b></summary>

- [iLogic: reglas, navegador y activadores `probado`](docs/05_automatizacion.md#i-ilogic)
- [Configuradores de producto y automatización de iProperties](docs/05_automatizacion.md#i-config)
- [Exportación automática de PDF, DXF y STEP `probado`](docs/05_automatizacion.md#i-export)
- [Gestión y personalización del Centro de contenido](docs/05_automatizacion.md#i-cc)

</details>

<details><summary><b>5. Documentación técnica 2D y manufactura</b></summary>

- [Normas de dibujo ISO / ASME `probado`](docs/06_dibujo.md#d-normas)
- [Vistas base, proyectadas, sección, detalle y rotura `probado`](docs/06_dibujo.md#d-vistas)
- [Acotado funcional `probado`](docs/06_dibujo.md#d-cotas)
- [Ajustes y tolerancias dimensionales (ISO 286)](docs/06_dibujo.md#d-iso286)
- [Tolerancias geométricas (GD&T) y datums](docs/06_dibujo.md#d-gdt)
- [Lista de piezas y globos `probado`](docs/06_dibujo.md#d-lista)

</details>

<details><summary><b>6. Gestión de datos y colaboración</b></summary>

- [Resolución de vínculos rotos y migración de versiones](docs/07_datos.md#g-vinculos)
- [Control de revisiones, ciclos de vida y check-in / check-out en Vault `no instalado`](docs/07_datos.md#g-vault)

</details>

<details><summary><b>7. Fundamentos y preparación de la geometría para FEA</b></summary>

- [FEA explicado para quien empieza](docs/08_fea-fund.md#f-novato)
- [Teoría en una página: la matriz de rigidez](docs/08_fea-fund.md#teoria-en-una-pagina-la-matriz-de-rigide)
- [Simplificación y defeaturing](docs/08_fea-fund.md#simplificacion-y-defeaturing)
- [Idealización: superficie media, vigas y masas puntuales](docs/08_fea-fund.md#idealizacion-superficie-media-vigas-y-ma)
- [Propiedades mecánicas de materiales](docs/08_fea-fund.md#propiedades-mecanicas-de-materiales)
- [Curvas esfuerzo-deformación](docs/08_fea-fund.md#curvas-esfuerzo-deformacion)

</details>

<details><summary><b>8. Análisis estático estructural (Análisis de tensión)</b></summary>

- [Restricciones y apoyos](docs/09_tension.md#restricciones-y-apoyos)
- [Cargas mecánicas](docs/09_tension.md#cargas-mecanicas)
- [Cargas remotas y conectores rígidos (RBE2 / RBE3)](docs/09_tension.md#cargas-remotas-y-conectores-rigidos-rbe2)
- [Contactos en ensambles](docs/09_tension.md#contactos-en-ensambles)
- [Receta completa: primer análisis estático de la base, en 12 pasos](docs/09_tension.md#t-receta)
- [Análisis modal (frecuencias naturales) dentro de Análisis de tensión](docs/09_tension.md#t-modal)
- [Análisis de estructura (vigas) para el bastidor](docs/09_tension.md#t-vigas)

</details>

<details><summary><b>9. Mallado avanzado y validación numérica</b></summary>

- [Control global y local de malla](docs/10_malla.md#control-global-y-local-de-malla)
- [Elementos lineales vs parabólicos; tetraedros, hexaedros y lámina](docs/10_malla.md#elementos-lineales-vs-parabolicos-tetrae)
- [Métricas de calidad de malla](docs/10_malla.md#metricas-de-calidad-de-malla)
- [Convergencia de malla (h-adaptativa)](docs/10_malla.md#convergencia-de-malla-h-adaptativa)
- [Diagnóstico y tratamiento de singularidades](docs/10_malla.md#diagnostico-y-tratamiento-de-singularida)

</details>

<details><summary><b>10. Análisis avanzados con Inventor Nastran</b></summary>

- [Paso a paso de un modal en Nastran](docs/11_nastran.md#paso-a-paso-de-un-modal-en-nastran)

</details>

<details><summary><b>11. Simulación dinámica y acoplamiento de cargas</b></summary>


</details>

<details><summary><b>12. Optimización paramétrica y de forma</b></summary>

- [Dimensiones paramétricas y tabla paramétrica](docs/13_optimizacion.md#dimensiones-parametricas-y-tabla-paramet)
- [Generador de forma (Shape Generator)](docs/13_optimizacion.md#generador-de-forma-shape-generator)
- [Flujo completo: de la forma del generador a la pieza fabricable](docs/13_optimizacion.md#o-flujo)
- [Paramétrica, generador de forma o diseño generativo: cuál usar](docs/13_optimizacion.md#o-comparar)

</details>

<details><summary><b>13. Diseño generativo y estructuras avanzadas (Inventor → Fusion)</b></summary>


</details>

<details><summary><b>14. Post-procesamiento y validación de resultados</b></summary>

- [Criterios de falla](docs/15_post.md#criterios-de-falla)
- [Lo que hay que mirar, en orden](docs/15_post.md#lo-que-hay-que-mirar-en-orden)
- [Informe técnico automático](docs/15_post.md#informe-tecnico-automatico)
- [Verificación analítica manual de la base](docs/15_post.md#verificacion-analitica-manual-de-la-base)

</details>

<details><summary><b>15. Tecnologías nuevas y hacia dónde va el diseño mecánico</b></summary>

- [Mapa de tecnologías](docs/16_nuevas.md#n-mapa)
- [Qué aprender después de este manual](docs/16_nuevas.md#n-ruta)

</details>

<details><summary><b>Anexos</b></summary>

- [Errores reales encontrados al construir el proyecto (y cómo evitarlos)](docs/17_anexos.md#x-lecciones)
- [Atajos por defecto y glosario español / inglés](docs/17_anexos.md#x-atajos)

</details>

## 🧩 Cómo leer los árboles de opciones

Cada comando de Inventor se explica así:

- **Opción (botón de la cinta)**: qué hace el comando y cuándo usarlo.
  - ↳ **Parámetro**: un campo o casilla del cuadro de diálogo.
    - ↳ *Subparámetro*: una opción dentro de ese campo.

Los nombres van en español como en Inventor 2024 y, entre paréntesis, en inglés. Las etiquetas `probado` marcan lo que se construyó de verdad en el proyecto modelo; `no instalado`, módulos que se explican sin capturas.

## 📁 Contenido del repositorio

| Carpeta / archivo | Qué es |
|---|---|
| [`docs/`](docs/) | El manual en Markdown, un archivo por módulo (lo que ves en GitHub) |
| [`index.html`](index.html) | El mismo manual como página web única |
| [`img/`](img/) | Capturas optimizadas que usa el manual |
| [`modelo/`](modelo/) | Archivos de Inventor del proyecto: piezas, ensambles, plano, Excel de parámetros, PDF, STEP y DXF |
| [`capturas_originales/`](capturas_originales/) | Capturas en PNG a resolución completa (respaldo) |
| [`fuente/`](fuente/) | Generadores (`build.py` → HTML, `build_md.py` → Markdown), textos de los árboles y scripts que construyeron el modelo vía la API de Inventor |

## 🛠️ Abrir el proyecto modelo en Inventor

1. Cierra todos los archivos en Inventor.
2. **Archivo › Gestionar › Proyectos › Nuevo › Nuevo proyecto de usuario único**, con la carpeta `modelo/` como espacio de trabajo.
3. Activa el proyecto (doble clic) y abre `MR-100_Reductor.iam`. Si pide resolver un vínculo, apunta a `modelo/`.

## ✏️ Editar el manual

1. Cambia los textos en `fuente/contenido/*.txt` (resúmenes, árboles, secciones) o los pasos en `fuente/index_base.html`.
2. Regenera las dos versiones:

```
python fuente/build.py
python fuente/build_md.py
```

Formato de los bloques de `fuente/contenido/*.txt`:

```
=== intro section=ID_SECCION
Párrafo de "qué vas a poder hacer".

=== tree after=ID_TITULO title="Título del árbol"
Opción :: qué hace
  Parámetro :: qué hace
    Subparámetro :: qué hace

=== html after=ID | before=ID | end=ID_SECCION
<h3 id="...">HTML tal cual</h3>
```

## Notas

- Inventor Nastran y Vault no estaban instalados en el equipo donde se hizo el manual: esas secciones se explican sin capturas.
- Los scripts de `fuente/scripts_inventor/` son de referencia y contienen rutas absolutas del equipo original.
