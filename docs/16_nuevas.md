[← 14. Post-procesamiento y validación de resultados](15_post.md) · [🏠 Índice](../README.md) · [Anexos →](17_anexos.md)

<a id="nuevas"></a>

# 15. Tecnologías nuevas y hacia dónde va el diseño mecánico `tendencias`

**En este módulo:** [Mapa de tecnologías](#n-mapa) · [Qué aprender después de este manual](#n-ruta)

Las herramientas cambian rápido. Este módulo resume las tecnologías que se están extendiendo en diseño y simulación, cómo se relacionan con Inventor y qué conviene aprender después de dominar el resto del manual. Las funciones exactas cambian en cada versión: revisa **Ayuda › Novedades** de tu Inventor y de Fusion.

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> Entender qué son el diseño generativo, la optimización topológica, las estructuras reticulares (lattice), la simulación en la nube y en tiempo real, la simulación sin malla, la IA aplicada al CAD, la automatización con la API y el gemelo digital, y decidir cuándo vale la pena usarlas en tus proyectos.

<a id="n-mapa"></a>

## Mapa de tecnologías

#### 🌳 Tecnologías nuevas: qué son y dónde las encuentras

- **Optimización topológica**: quitar el material que no trabaja dentro de un volumen. En Inventor: Generador de forma (módulo 12).
- **Diseño generativo**: muchas soluciones automáticas según objetivos, materiales y procesos; en la nube. En Autodesk: Fusion (módulo 13).
- **Estructuras reticulares (lattice)**: rellenar el interior de una pieza impresa en 3D con celdas repetidas (giroides, panales, rejillas) para aligerar, absorber impactos o disipar calor.
  - ↳ **Dónde**: Fusion (diseño volumétrico y extensiones de fabricación aditiva), Netfabb y otros programas de fabricación aditiva.
  - ↳ **Variables**: tipo de celda, tamaño de celda, espesor de barra, gradación (más denso donde hay más tensión).
- **Fabricación aditiva metálica y polimérica**: diseñar para impresión: sin ángulos de desmoldeo, con voladizos menores de unos 45°, soportes mínimos y orientación de construcción.
  - ↳ **En Inventor**: Entornos > Impresión 3D prepara la pieza, orientación y exportación (STL, 3MF).
- **Simulación en la nube**: el cálculo se ejecuta en servidores, no en tu PC: muchos casos a la vez y modelos grandes sin bloquear tu equipo.
  - ↳ **Fusion Simulation**: estático, modal, térmico, pandeo, no lineal, simulación de eventos (caídas e impactos), moldeo por inyección y estudios electrónicos, según la licencia.
- **Simulación en tiempo real y sin malla**: resultados aproximados mientras cambias la geometría, sin preparar una malla.
  - ↳ **Ejemplos del mercado**: Ansys Discovery (tiempo real con GPU), Altair SimSolid (sin malla, ensambles grandes). Sirven para explorar rápido; la validación final sigue siendo un FEA convencional con convergencia.
- **IA aplicada al CAD**: funciones que automatizan tareas repetitivas.
  - ↳ **Planos automáticos**: generar vistas, cotas y lista de piezas de forma automática (Fusion ya ofrece dibujos automatizados).
  - ↳ **Restricciones automáticas de boceto**: proponer cotas y restricciones para dejar un boceto completo.
  - ↳ **Asistentes de texto**: preguntar en lenguaje natural cómo hacer algo o pedir una acción.
  - ↳ **Búsqueda de piezas similares**: encontrar piezas parecidas en bibliotecas para reutilizarlas.
- **Automatización con la API de Inventor**: todo lo que haces con el ratón se puede programar en VB.NET, C# o Python (vía COM).
  - ↳ **iLogic**: reglas dentro de Inventor (módulo 4).
  - ↳ **Complementos (Add-ins)**: aplicaciones propias con botones en la cinta.
  - ↳ **Agentes de IA conectados a Inventor**: este mismo manual se construyó así: un asistente de IA controló Inventor por la API para crear las piezas, el ensamble, el plano, los estudios y las capturas.
- **Integración Inventor–Fusion**: la pestaña Fusion de Inventor envía modelos para usar diseño generativo, CAM o simulación en la nube y trae los resultados.
- **Gemelo digital (Digital Twin)**: modelo 3D conectado a los datos reales de la máquina en funcionamiento (sensores) para predecir mantenimiento y comparar con la simulación.
- **Colaboración en la nube y PDM**: Vault, Autodesk Docs y Fusion Manage: datos en un servidor central, revisiones, flujos de aprobación y acceso desde cualquier lugar.
- **Realidad aumentada y virtual**: revisar diseños a escala real con gafas o tabletas antes de fabricar.
- **Diseño de fábricas**: Factory Design Utilities para distribuir máquinas y transportadores en una planta en 2D y 3D.

<a id="n-ruta"></a>

## Qué aprender después de este manual

1. **Domina la validación**: convergencia, singularidades y verificación a mano (módulos 9 y 14). Es lo que separa a quien colorea modelos de quien hace ingeniería.
2. **Aprende iLogic y un poco de la API**: automatizar te ahorra más horas que cualquier comando nuevo.
3. **Haz un diseño generativo completo** en Fusion con la base MR-001: conserva agujeros y alojamiento, obstáculo en el espacio del eje, dos casos de carga, aluminio y acero, fresado de 3 ejes e impresión 3D. Compara con lo que dio el Generador de forma.
4. **Diseña una pieza para impresión 3D** con estructura reticular interior y valídala.
5. **Pasa a Inventor Nastran** cuando necesites no linealidad, fatiga o vibraciones.
6. **Sigue las novedades**: cada versión de Inventor y Fusion añade funciones de automatización e IA; revisa la página de novedades al actualizar.

---

[← 14. Post-procesamiento y validación de resultados](15_post.md) · [🏠 Índice](../README.md) · [Anexos →](17_anexos.md)
