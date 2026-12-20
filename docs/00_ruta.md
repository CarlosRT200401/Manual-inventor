[🏠 Índice](../README.md) · [0. Preparación: antes de dibujar la primera línea →](01_preparacion.md)

<a id="ruta"></a>

# Ruta de aprendizaje: de novato a maestro

**En este módulo:** [Cómo leer este manual](#r-leer) · [Los cinco niveles](#r-niveles)

Inventor es un programa de **diseño mecánico 3D paramétrico**: dibujas piezas en 3D a partir de bocetos con medidas, las unes en ensambles que se mueven como la máquina real, sacas planos para el taller y compruebas por simulación si van a aguantar. "Paramétrico" quiere decir que todo queda gobernado por números: si cambias una medida, el modelo, el ensamble y el plano se actualizan solos.

<a id="r-leer"></a>

## Cómo leer este manual

Cada módulo empieza con un recuadro de nota que resume **qué vas a poder hacer**. Después vienen los **árboles de opciones**: cada botón de Inventor con lo que hace, sus parámetros y los subparámetros de cada uno, en este formato:

#### 🌳 Ejemplo de árbol

- **Opción (botón de la cinta)**: qué hace el comando y cuándo usarlo.
  - ↳ **Parámetro**: un campo o casilla del cuadro de diálogo de ese comando.
    - ↳ *Subparámetro*: una opción dentro de ese campo (por ejemplo, cada valor de una lista desplegable).
  - ↳ **Otro parámetro**: …

**Opción / comando** → ↳ **parámetro** → ↳ *subparámetro*

Los nombres van en español como en Inventor 2024 y, entre paréntesis, en inglés, porque los tutoriales de internet suelen estar en inglés. Las secciones con pasos numerados son recetas que se hicieron de verdad en el proyecto modelo: síguelas con Inventor abierto.

<a id="r-niveles"></a>

## Los cinco niveles

| Nivel | Qué logras | Temas | Ejercicio |
|---|---|---|---|
| **1 · Novato** | Te mueves por la pantalla y haces tu primera pieza. | [Interfaz y ratón](01_preparacion.md#p-interfaz)<br>[Boceto restringido](02_piezas.md#m-boceto)<br>[Extrusión, agujero, empalme](02_piezas.md#m-operaciones) | la placa base MR-001 con medidas fijas. |
| **2 · Usuario** | Piezas paramétricas, ensambles simples y planos. | [Parámetros](02_piezas.md#m-parametros)<br>[Colocar](04_ensambles.md#a-colocar) y [Uniones](04_ensambles.md#a-uniones)<br>[Vistas](06_dibujo.md#d-vistas) y [cotas](06_dibujo.md#d-cotas) | base + eje + plano acotado. |
| **3 · Avanzado** | Chapa, estructuras, normalizados, variantes. | [Chapa](03_especiales.md#c-reglas) y [estructuras](03_especiales.md#e-frame)<br>[Centro de contenido](03_especiales.md#e-cc)<br>[Estados de modelo](02_piezas.md#m-estados) | guarda de chapa con DXF y bastidor. |
| **4 · Experto** | Diseño top-down, automatización y FEA. | [Esqueletos](02_piezas.md#m-derivar) y [top-down](04_ensambles.md#a-topdown)<br>[iLogic](05_automatizacion.md#i-ilogic)<br>[Análisis de tensión](09_tension.md#tension) | regla iLogic + estudio estático de la base. |
| **5 · Maestro** | Validas, optimizas y usas las tecnologías nuevas. | [Convergencia](10_malla.md#malla) y [verificación](15_post.md#post)<br>[Generador de forma](13_optimizacion.md#optimizacion)<br>[Generativo, IA, nube](16_nuevas.md#nuevas) | aligerar la base un 50% y demostrar que aguanta. |

---

[🏠 Índice](../README.md) · [0. Preparación: antes de dibujar la primera línea →](01_preparacion.md)
