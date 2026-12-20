[← 9. Mallado avanzado y validación numérica](10_malla.md) · [🏠 Índice](../README.md) · [11. Simulación dinámica y acoplamiento de cargas →](12_dinamica.md)

<a id="nastran"></a>

# 10. Análisis avanzados con Inventor Nastran `no instalado`

Inventor Nastran es un complemento aparte (incluido en Product Design & Manufacturing Collection). Al instalarlo aparece **Entornos › Inventor Nastran**. El flujo es siempre: **Análisis nuevo** (tipo) › idealizaciones y materiales › restricciones › cargas › contactos/conectores › malla › ejecutar › resultados.

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> **Inventor Nastran** es el solucionador profesional de Autodesk (el mismo núcleo que se usa en aeronáutica). Hace todo lo que Análisis de tensión no puede: materiales que plastifican, grandes deformaciones, contactos con fricción, pandeo, vibraciones (modal, armónico, aleatorio), transitorios, caídas e impactos, transferencia de calor, fatiga y materiales compuestos. Este equipo no lo tiene instalado, así que no hay capturas, pero el árbol describe su interfaz para que la reconozcas cuando lo abras.

#### 🌳 Inventor Nastran: árbol del modelo y cinta

- **Análisis (Analysis)**: tipo de estudio. Clic derecho > Editar.
  - ↳ **Tipo**: estático lineal, estático no lineal, modos normales (modal), pandeo lineal y no lineal, transitorio lineal y no lineal, respuesta en frecuencia, vibración aleatoria, espectro de respuesta (sismo), impacto/caída (explícito), transferencia de calor estacionaria y transitoria, fatiga (alta y baja), multiaxial.
  - ↳ **Opciones**: unidades, salida de resultados (tensiones, deformaciones, fuerzas en nudos), número de modos, pasos de carga.
- **Idealizaciones (Idealizations)**: tipo de elemento y propiedades.
  - ↳ **Sólido**: tetraedros/hexaedros para piezas macizas.
  - ↳ **Lámina (Shell)**: espesor para chapas y superficies medias.
  - ↳ **Línea (Beam/Rod)**: vigas y barras con sección.
  - ↳ **Masa concentrada / Elementos de masa**: masas puntuales unidas con RBE.
  - ↳ **Compuesto (Laminate)**: capas con espesor y orientación.
- **Materiales**: isótropo, ortótropo 2D/3D, anisótropo, hiperelástico, elastoplástico (bilineal o curva), térmicas; curvas S-N para fatiga.
- **Restricciones**: fija, pasador, sin fricción, simetría, antisimetría, desplazamiento impuesto, rotación impuesta.
- **Cargas**: fuerza, momento, presión, presión hidrostática, gravedad, aceleración, rotacional (centrífuga), carga de rodamiento, perno (precarga), temperatura, flujo de calor, convección, radiación; con tablas en función del tiempo o la frecuencia.
- **Contactos (Surface Contact)**: unido, separación, deslizamiento, separación sin deslizamiento, desfase unido (une caras con hueco), con coeficiente de fricción.
- **Conectores**: elementos de unión.
  - ↳ **Rígido RBE2**: une nodos como cuerpo rígido (añade rigidez).
  - ↳ **Interpolación RBE3**: reparte una carga sin rigidizar.
  - ↳ **Perno (Bolt)**: modela tornillo con precarga entre agujeros.
  - ↳ **Muelle, amortiguador, barra, cable**: uniones elásticas.
- **Malla**: control fino.
  - ↳ **Configuración de malla**: tamaño, parabólica o lineal, malla continua entre piezas.
  - ↳ **Control de malla local**: por cara, arista o cuerpo.
  - ↳ **Malla de barrido / hexaedros**: para piezas extruidas.
  - ↳ **Calidad de malla**: relación de aspecto, jacobiano, oblicuidad.
- **Casos de carga (Subcases)**: varias combinaciones de cargas y restricciones en un mismo estudio.
- **Ejecutar (Run)**: resolución local en tu PC.
- **Resultados**: tensiones, desplazamientos, deformación plástica, modos, curvas XY (respuesta en el tiempo o frecuencia), vida a fatiga, daño, temperatura.
- **Optimización y estudios de parámetros**: variar parámetros y comparar.

#### 🌳 Qué análisis elegir según la pregunta

- **¿Aguanta con la carga normal?**: estático lineal (o Análisis de tensión).
- **¿Se deforma permanentemente? / ¿cuánto se plastifica?**: estático no lineal con material elastoplástico.
- **¿Vibra o entra en resonancia con el motor?**: modos normales y después respuesta en frecuencia.
- **¿Se pandea una columna o una chapa comprimida?**: pandeo lineal (factor de carga crítica); si está cerca de 1, pandeo no lineal.
- **¿Qué pasa si se cae al suelo?**: impacto/caída explícito.
- **¿Cuántos ciclos aguanta?**: fatiga (curva S-N, Goodman, regla de Miner).
- **¿Se calienta o se dilata?**: transferencia de calor y después estático con cargas térmicas.
- **¿Aguanta el transporte en camión o un sismo?**: vibración aleatoria (PSD) o espectro de respuesta.

| Análisis | Para qué | Datos clave | Resultado |
|---|---|---|---|
| Modal | Frecuencias naturales y modos (evitar resonancia) | Número de modos, rango de frecuencia; con o sin restricciones | Hz de cada modo y animación |
| Pandeo lineal | Carga crítica de columnas y chapas comprimidas | Carga de referencia, número de modos | Factor de carga de pandeo (FS de pandeo) |
| Pandeo no lineal | Pandeo con imperfecciones y plasticidad | Incrementos de carga, material no lineal | Curva carga-desplazamiento |
| Transitorio | Respuesta en el tiempo (golpe, arranque) | Paso de tiempo, duración, amortiguamiento, carga f(t) | Desplazamiento/tensión vs tiempo |
| Respuesta en frecuencia | Excitación armónica (motor desbalanceado) | Rango de Hz, amortiguamiento modal | Amplitudes vs frecuencia |
| Vibración aleatoria | Espectros PSD (transporte, aeroespacial) | PSD de entrada, modos | RMS, 3σ |
| Estático no lineal | Grandes deformaciones, plasticidad, contacto con fricción | Material elastoplástico, incrementos, fricción | Tensión, deformación plástica |
| Impacto/caída (explícito) | Caída libre y choques | Altura o velocidad, tiempo, superficie de impacto | Tensiones en el tiempo |
| Fatiga | Vida a cargas cíclicas (alto y bajo ciclaje) | Curva S-N o ε-N, factor de superficie, ciclo de carga | Vida en ciclos, daño acumulado (Miner) |
| Fractura y compuestos | Grietas; laminados | Capas, orientación, material ortótropo, criterio (Tsai-Wu) | Índices de falla por capa |

<a id="paso-a-paso-de-un-modal-en-nastran"></a>

## Paso a paso de un modal en Nastran

1. Entornos › Inventor Nastran › clic derecho en *Análisis* › Editar › Tipo **Modos normales**, número de modos 6.
2. Idealizaciones: sólido (material Acero). Restricción fija en la cara trasera de la base.
3. Malla: tamaño 4 mm, parabólica. Ejecutar.
4. Resultados › Modos: lee cada frecuencia; anima. Compara la primera frecuencia con la velocidad del motor (1 500 rpm = 25 Hz): mantén al menos 20 a 30% de margen.

---

[← 9. Mallado avanzado y validación numérica](10_malla.md) · [🏠 Índice](../README.md) · [11. Simulación dinámica y acoplamiento de cargas →](12_dinamica.md)
