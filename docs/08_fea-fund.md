Anterior: [6. Gestión de datos y colaboración](07_datos.md) | [Índice](../README.md) | Siguiente: [8. Análisis estático estructural (Análisis de tensión)](09_tension.md)

<a id="fea-fund"></a>

# 7. Fundamentos y preparación de la geometría para FEA

**En este módulo:** [FEA explicado para quien empieza](#f-novato) · [Teoría en una página: la matriz de rigidez](#teoria-en-una-pagina-la-matriz-de-rigide) · [Simplificación y defeaturing](#simplificacion-y-defeaturing) · [Idealización: superficie media, vigas y masas puntuales](#idealizacion-superficie-media-vigas-y-ma) · [Propiedades mecánicas de materiales](#propiedades-mecanicas-de-materiales) · [Curvas esfuerzo-deformación](#curvas-esfuerzo-deformacion)

> [!NOTE]
> **Resumen del módulo**
>
> El **análisis por elementos finitos (FEA)** responde a la pregunta "¿esta pieza aguanta?" antes de fabricarla. Inventor divide la pieza en miles de pequeños tetraedros (la **malla**), aplica las cargas y los apoyos que tú defines y calcula cuánto se deforma cada punto y qué **tensión** soporta el material. Si la tensión supera el **límite elástico**, la pieza queda deformada para siempre; el **factor de seguridad** dice cuántas veces más carga podría aguantar.
>
> En este módulo entiendes los conceptos sin necesidad de matemáticas avanzadas, aprendes a preparar la geometría (quitar detalles inútiles, simplificar a láminas o vigas) y a elegir el modelo de material correcto. En los módulos 8 a 14 lo aplicas: análisis estático, mallado y convergencia, análisis avanzados con Nastran, cargas desde la simulación de movimiento, optimización y lectura crítica de resultados.

<a id="f-novato"></a>

## FEA explicado para quien empieza

#### Vocabulario mínimo de FEA

- **Malla (Mesh)**: la pieza dividida en pequeños elementos (tetraedros). Más fina = más precisa pero más lenta.
  - **Nodo**: cada esquina (y punto medio) de los elementos; ahí se calculan los desplazamientos.
  - **Elemento**: cada tetraedro. Inventor usa tetraedros parabólicos de 10 nodos.
- **Restricción (Constraint)**: por dónde está sujeta la pieza (atornillada, apoyada, pivotando). Sin restricciones el cálculo no se puede resolver: la pieza "saldría volando".
- **Carga (Load)**: fuerza, presión, par, peso o aceleración que recibe la pieza.
- **Desplazamiento (Displacement)**: cuánto se mueve cada punto, en mm. Es lo primero que se mira.
- **Tensión (Stress)**: fuerza interna por unidad de área, en MPa (N/mm²). Dice qué tan "cargado" está el material.
  - **Tensión de Von Mises**: una sola cifra que combina todas las tensiones; se compara con el límite elástico en metales.
  - **Tensiones principales**: tracción máxima (1ª) y compresión máxima (3ª); para materiales frágiles.
- **Deformación unitaria (Strain)**: cuánto se estira el material en proporción (sin unidad, ej. 0,001 = 0,1%).
- **Límite elástico (Yield Strength)**: tensión a partir de la cual el metal queda deformado para siempre. Acero S235: 235 MPa.
- **Resistencia a tracción (Ultimate)**: tensión a la que rompe.
- **Factor de seguridad (Safety Factor)**: límite elástico / tensión máxima. Mayor que 1 aguanta; en máquinas se busca 2 o más.
- **Módulo de Young (E)**: rigidez del material. Acero 210 000 MPa, aluminio 70 000 MPa.
- **Coeficiente de Poisson**: cuánto adelgaza el material al estirarlo (acero 0,3).
- **Convergencia**: comprobar que al afinar la malla el resultado ya no cambia.
- **Singularidad**: punto donde la tensión sale infinita por un defecto del modelo (esquina viva, carga en un punto).

Imagina la pieza hecha de miles de cubitos de gelatina unidos entre sí. Si empujas un lado, cada cubito se aplasta un poco y empuja a sus vecinos. FEA hace exactamente eso con ecuaciones: calcula cuánto se mueve cada esquina de cada cubito (los **nodos**) y, de ahí, cuánto se estira o comprime el material en cada punto. Lo que tú defines es **dónde está sujeta** la pieza, **qué fuerzas** recibe y **de qué material** es. Si alguna de esas tres cosas está mal, el resultado no será válido aunque se vea correcto.

<a id="teoria-en-una-pagina-la-matriz-de-rigide"></a>

## Teoría en una página: la matriz de rigidez

El sólido se divide en elementos unidos por nodos. Cada elemento tiene una rigidez; ensambladas forman el sistema **[K]{u} = {F}**: K es la matriz de rigidez global, u los desplazamientos nodales (incógnitas) y F las cargas. Con u se obtienen deformaciones (ε = B·u) y tensiones (σ = D·ε).

Ejemplo de una barra axial de 2 nodos: k = (E·A/L) · [[1, −1], [−1, 1]]. Si E = 210 GPa, A = 100 mm², L = 1000 mm, k = 21 000 N/mm; con 5 000 N el extremo libre se desplaza 0,238 mm. FEA resuelve miles de estas ecuaciones a la vez.

Hipótesis del análisis estático lineal de Inventor: pequeñas deformaciones, material elástico lineal, cargas constantes, contactos lineales.

<a id="simplificacion-y-defeaturing"></a>

## Simplificación y defeaturing

#### Herramientas de preparación de geometría

- **Estado de modelo FEA**: variante de la pieza con detalles suprimidos; el estudio puede usarla sin tocar la pieza de fabricación.
- **Suprimir operaciones**: empalmes pequeños, chaflanes, roscas, texto repujado.
- **Simplificar (en el entorno de análisis)**: excluir componentes o cuerpos del análisis.
- **Buscar cuerpos finos (Find Thin Bodies)**: detecta piezas delgadas candidatas a lámina.
- **Superficie media (Midsurface)**: crea la lámina en el centro del espesor.
- **Desfase (Offset)**: crea la lámina desde una cara exterior con espesor hacia dentro o fuera.
- **Partir caras (Split Face)**: crea una zona exacta en una cara para aplicar una carga solo ahí (la huella de un tornillo, una arandela).

1. Crea un **estado de modelo** "FEA" y suprime ahí empalmes pequeños lejos de zonas críticas, logos, roscas, chaflanes cosméticos y agujeros pequeños sin carga.
2. En ensambles, quita tornillería (sustitúyela por contactos o restricciones) y piezas sin función estructural (suprimirlas o excluirlas del análisis).
3. **Análisis › Buscar cuerpos finos** detecta chapas aptas para elementos lámina.
4. Mantén los empalmes en las zonas de concentración de tensiones (ahí es donde quieres el resultado).

<a id="idealizacion-superficie-media-vigas-y-ma"></a>

## Idealización: superficie media, vigas y masas puntuales

- **Superficie media** (**Análisis › Superficie media**): convierte una pieza de pared delgada en una lámina con espesor; mucho más rápido y preciso a flexión. **Desfase** hace lo mismo usando una cara exterior.
- **Vigas**: los miembros del Generador de estructuras se analizan como vigas en **Entornos › Análisis de estructura** (diagramas de momento, cortante, deformada).
- **Masa concentrada**: en Stress Analysis se modela un componente pesado sustituyéndolo por una pieza simple con su masa, o usando una carga remota con su peso; en Inventor Nastran existe *Masa concentrada* unida con RBE.

<a id="propiedades-mecanicas-de-materiales"></a>

## Propiedades mecánicas de materiales

- **Isótropo**: mismas propiedades en todas direcciones (acero, aluminio). Necesita E, ν, densidad, límite elástico y resistencia última. Es lo que usa Análisis de tensión.
- **Ortótropo**: tres direcciones principales (madera, laminados); **anisótropo**: general (compuestos). Solo en Nastran.
- Edita y crea materiales en **Administrar › Materiales** (Navegador de materiales): pestaña **Físico** con módulo de Young, Poisson, fluencia, tracción y densidad. Comprueba siempre que el material tiene estos valores antes de analizar.

<a id="curvas-esfuerzo-deformacion"></a>

## Curvas esfuerzo-deformación

- **Elástico-lineal**: σ = E·ε hasta la fluencia. Válido si el resultado queda por debajo del límite elástico (FS > 1).
- **Elastoplástico** (bilineal o multilineal): tras la fluencia el material sigue con un módulo tangente menor. Requiere análisis no lineal (Nastran).
- **Hiperelástico** (Mooney-Rivlin, Neo-Hookean, Ogden): elastómeros y gomas con grandes deformaciones. Solo Nastran no lineal.

---

Anterior: [6. Gestión de datos y colaboración](07_datos.md) | [Índice](../README.md) | Siguiente: [8. Análisis estático estructural (Análisis de tensión)](09_tension.md)
