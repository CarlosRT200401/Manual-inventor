[← 11. Simulación dinámica y acoplamiento de cargas](12_dinamica.md) · [🏠 Índice](../README.md) · [13. Diseño generativo y estructuras avanzadas (Inventor → Fusion) →](14_generativo.md)

<a id="optimizacion"></a>

# 12. Optimización paramétrica y de forma `probado`

**En este módulo:** [Dimensiones paramétricas y tabla paramétrica](#dimensiones-parametricas-y-tabla-paramet) · [Generador de forma (Shape Generator)](#generador-de-forma-shape-generator) · [Flujo completo: de la forma del generador a la pieza fabricable](#o-flujo) · [Paramétrica, generador de forma o diseño generativo: cuál usar](#o-comparar)

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> **Optimizar** es dejar que el ordenador busque la mejor pieza. Hay dos caminos. La **optimización paramétrica** prueba combinaciones de medidas que tú eliges (espesor de 10 a 16 mm, radio de 3 a 8) y te dice cuál cumple los límites con menos masa. La **optimización topológica**, que en Inventor se llama **Generador de forma** (Shape Generator), parte de un bloque de material y quita todo lo que no trabaja, dejando una forma orgánica parecida a un hueso. Aquí aprendes las dos, con cada opción explicada, y el flujo completo para pasar de la forma "nube" que propone el generador a una pieza real que se puede fabricar y validar.

<a id="dimensiones-parametricas-y-tabla-paramet"></a>

## Dimensiones paramétricas y tabla paramétrica

1. Crea el estudio como **Dimensiones paramétricas** (o cambia en Editar estudio).
2. En el navegador, clic derecho en la pieza › **Mostrar parámetros**: marca los que variarán (esp, D_boss, r_f).
3. **Análisis › Tabla paramétrica**: para cada parámetro define rango (`10-16`) o lista (`10,12,14`); arrastra al panel **Restricciones de diseño** los resultados con límites (von Mises < 150 MPa, masa mínima, FS > 2).
4. Simular todas las configuraciones; el deslizador muestra cada combinación y **Generar la mejor** crea la configuración óptima en el modelo.

![Tabla paramétrica](../img/09_20_tabla_parametrica.jpg)

*Tabla paramétrica abierta en la parte inferior (Restricciones de diseño).*

<a id="generador-de-forma-shape-generator"></a>

## Generador de forma (Shape Generator)

#### 🌳 Generador de forma: botón por botón

- **Generador de forma (Modelo 3D > Explorar)**: abre el entorno de optimización topológica sobre la pieza actual.
  - ↳ **Estudio**: como en Análisis de tensión, puedes tener varios estudios por pieza.
- **Material**: material de la pieza (necesita E, Poisson y densidad).
- **Restricciones**: fija, de pasador, sin fricción (las mismas que en Análisis de tensión). Pon las sujeciones reales; si están mal, la forma resultante no sirve.
- **Cargas**: fuerza, presión, momento, rodamiento, gravedad, cargas de cuerpo, remota.
  - ↳ **Varios casos de carga**: si la pieza trabaja de varias maneras (carga de trabajo, de montaje, golpe lateral), defínelas como casos distintos para que la forma resista todas; si las sumas en un solo caso, la forma solo resiste la combinación.
- **Conservar región (Preserve Region)**: volumen que el generador no puede quitar.
  - ↳ **Geometría**: cara, cuerpo o caja/cilindro alrededor de agujeros, apoyos y zonas de unión.
  - ↳ **Desfase / espesor**: cuánto material mínimo dejar alrededor (por ejemplo 5 mm alrededor de cada agujero).
  - ↳ **Forma**: envolvente de caja o cilindro.
- **Plano de simetría**: obliga a que el resultado sea simétrico respecto a uno, dos o tres planos (más fácil de fabricar y de remodelar).
- **Configuración del generador de forma**: objetivos y límites.
  - ↳ **Objetivo**: maximizar la rigidez (la opción del generador de Inventor).
  - ↳ **Reducción de masa**: porcentaje a quitar (60% = queda el 40%) o masa objetivo en kg.
  - ↳ **Tamaño mínimo de miembro (Minimum Member Size)**: espesor mínimo de cualquier nervio o barra; ponlo según tu proceso (3 a 5 mm en fresado o fundición, menos en impresión 3D).
  - ↳ **Resolución de malla**: tamaño de elemento del cálculo; más fino = formas con más detalle y cálculo más lento. Empieza grueso para explorar y afina al final.
  - ↳ **Opciones avanzadas**: control de malla, tolerancias de convergencia.
- **Generar forma (Generate Shape)**: ejecuta la optimización. Muestra la masa conservada.
- **Resultados**: la forma como malla, con regulador de densidad para ver más o menos material.
- **Subir de nivel la forma (Promote Shape)**: envía la malla resultante al entorno de pieza como cuerpo de malla de referencia.
- **Exportar**: STL u OBJ para impresión 3D o para trabajar la malla en otro programa.

1. **Modelo 3D › Generador de forma**. Lee el aviso: genera una forma conceptual que debes remodelar y validar.
2. Material, restricciones y cargas como en Análisis de tensión.
3. **Conservar región**: zonas que no se pueden tocar (alrededor de agujeros, caras de apoyo) con un margen.
4. **Plano de simetría**: fuerza forma simétrica.
5. **Configuración del generador de forma**: objetivo **maximizar rigidez**, reducción de masa (60%) o masa destino, **tamaño mínimo de miembro** (espesor mínimo fabricable) y resolución de malla.
6. **Generar forma** y revisar. **Subir de nivel la forma** envía la malla al entorno de pieza como referencia.
7. **Malla a BRep** (Mesh to BRep): **Modelo 3D › Malla › Convertir**, o remodelar con bocetos y Forma libre sobre la malla. Valida la pieza final con un nuevo análisis de tensión.

![Generador de forma bienvenida](../img/10_00_bienvenida_generador_forma.jpg)

*Aviso inicial del Generador de forma.*

![Generador de forma](../img/10_01_generador_forma_entrada.jpg)

*Cinta del Generador de forma.*

![Región conservada](../img/10_02_region_conservada.jpg)

*Conservar región.*

![Plano de simetría](../img/10_03_plano_simetria.jpg)

*Plano de simetría.*

![Configuración](../img/10_04_config_generador_forma.jpg)

*Configuración: maximizar rigidez, reducir masa 60% (3,38 kg a 1,35 kg), tamaño mínimo de miembro y resolución de malla.*

<a id="o-flujo"></a>

## Flujo completo: de la forma del generador a la pieza fabricable

1. **Duplica la pieza** o crea un estado de modelo "Optimizada": nunca trabajes sobre el original validado.
2. En el generador define cargas y restricciones **iguales a las del análisis de tensión** que ya validaste. Usa varios casos de carga si la pieza trabaja de varias formas.
3. **Conservar región** alrededor de cada agujero, del alojamiento del eje y de las caras de apoyo, con un margen de 3 a 5 mm.
4. **Simetría** si el diseño lo admite. Empieza con reducción de masa moderada (40–50%) y resolución gruesa: varios intentos rápidos enseñan más que uno lento.
5. **Generar forma** y mira la malla: ¿por dónde viaja la carga? Las barras que aparecen son los caminos de carga.
6. **Subir de nivel** la forma. En la pieza aparece como cuerpo de malla de referencia.
7. **Remodela por encima** con herramientas de sólidos: bocetos sobre planos de simetría siguiendo la silueta de la malla, extrusiones, empalmes grandes, nervios y vaciados. Para formas orgánicas usa **Forma libre** y ajusta la jaula a la malla. Piensa en el proceso: en fresado, caras planas y radios de herramienta; en fundición, ángulos de salida y espesores uniformes; en impresión 3D, puedes acercarte mucho a la forma orgánica.
8. Si la malla es sencilla, prueba a convertirla directamente a sólido (comando de malla a BRep o el complemento Mesh Enabler, según la versión); el resultado suele ser pesado y difícil de editar, por eso remodelar suele ser mejor.
9. **Valida** la pieza nueva con un **Análisis de tensión** y comprueba factor de seguridad, desplazamiento y convergencia. El generador no garantiza resistencia: solo reparte el material.
10. Compara masa y FS con la pieza original y documenta la decisión.

> [!TIP]
> **Caso del proyecto**
>
> En la base MR-001 el cálculo a mano da FS ≈ 67: tiene muchísimo material de sobra. Con un 60% de reducción el generador propone pasar de 3,38 kg a 1,35 kg; la pieza remodelada debe volver a analizarse antes de aceptarla.

<a id="o-comparar"></a>

## Paramétrica, generador de forma o diseño generativo: cuál usar

| Herramienta | Qué varía | Resultado | Cuándo usarla |
|---|---|---|---|
| Tabla paramétrica (Inventor) | Medidas que tú eliges | La mejor combinación de valores | La forma ya es buena; solo falta afinar espesores y radios |
| Generador de forma (Inventor) | Dónde hay material dentro de un volumen | Una malla orientativa que remodelas | Aligerar una pieza existente; ideas de forma en minutos, en tu PC |
| Diseño generativo (Fusion) | La forma completa, con procesos de fabricación y materiales | Decenas de diseños sólidos ya fabricables para comparar | Piezas nuevas con objetivos de masa o coste, varios materiales y procesos |

---

[← 11. Simulación dinámica y acoplamiento de cargas](12_dinamica.md) · [🏠 Índice](../README.md) · [13. Diseño generativo y estructuras avanzadas (Inventor → Fusion) →](14_generativo.md)
