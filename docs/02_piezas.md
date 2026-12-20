[← 0. Preparación: antes de dibujar la primera línea](01_preparacion.md) · [🏠 Índice](../README.md) · [2. Chapa, estructuras, tuberías y Design Accelerator →](03_especiales.md)

<a id="piezas"></a>

# 1. Modelado de piezas de nivel avanzado

**En este módulo:** [Estrategia paramétrica e intención de diseño](#m-intencion) · [Parámetros de usuario y ecuaciones `probado`](#m-parametros) · [Boceto totalmente restringido `probado`](#m-boceto) · [Extrusión, agujero, patrón, empalme y chaflán `probado`](#m-operaciones) · [Material e iProperties `probado`](#m-material) · [Revolución, chavetero y rosca: el eje `probado`](#m-revolucion) · [Vincular parámetros con Excel `probado`](#m-excel) · [Estados de modelo `probado`](#m-estados) · [Multicuerpo y Crear componentes `probado`](#m-multicuerpo) · [Derivar y esqueletos maestros `probado`](#m-derivar) · [Superficies: solevación, parche y coser `probado`](#m-superficies) · [Continuidad tangente (G1), de curvatura (G2) y barrido `probado`](#m-continuidad) · [Análisis de cebra, curvatura y ángulo de salida `probado`](#m-analisis) · [Forma libre (T-Splines)](#m-formalibre)

Se construye la base **MR-001** completamente parametrizada: cambiando un número (largo, ancho, diámetro del eje) todo el modelo se recalcula sin errores.

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> Una **pieza** (.ipt) se construye siempre igual: **boceto 2D** con medidas, luego una **operación** que lo convierte en sólido (extrusión, revolución, barrido...) y después operaciones que lo modifican (agujeros, empalmes, patrones, vaciados). En este módulo aprendes a dibujar bocetos que no se deforman (totalmente restringidos), a gobernar todo con **parámetros** y fórmulas, a usar cada operación del panel Crear y Modificar, a crear planos y ejes de trabajo cuando no hay una cara donde dibujar, a hacer **variantes** de una misma pieza (estados de modelo, Excel), a trabajar con **varios cuerpos** en una pieza y repartirlos en piezas separadas, y a modelar formas orgánicas con **superficies** y **forma libre**.
>
> Al terminar podrás modelar el 90% de las piezas mecánicas que existen: placas, ejes, carcasas, soportes, tapas, mangos y tolvas, y cambiar sus medidas en segundos sin que nada falle.

<a id="m-intencion"></a>

## Estrategia paramétrica e intención de diseño

- **Empieza desde el origen**: proyecta el punto de origen y acota la geometría respecto a él (simetrías al centro). Así las operaciones de ensamble usan los planos de origen.
- **Boceto simple, operaciones explícitas**: deja empalmes, chaflanes y patrones para operaciones 3D, no los dibujes en el boceto.
- **Orden lógico**: forma base › operaciones que agregan › que quitan › patrones › empalmes/chaflanes › cosméticas (roscas).
- **Cotas con significado**: acota lo que el plano necesita (distancia entre agujeros, no al borde del chaflán).
- **Nombra** operaciones, bocetos y parámetros. Pulsa F2 o doble clic lento en el navegador.
- **Prueba la robustez**: cambia los parámetros a valores extremos y verifica que no hay operaciones en rojo.

![Pieza nueva](../img/01_01_pieza_nueva.jpg)

*Pieza nueva: pestaña Modelo 3D y navegador con Estados del modelo, Vista y Origen (planos YZ, XZ, XY, ejes y punto central).*

<a id="m-parametros"></a>

## Parámetros de usuario y ecuaciones `probado`

#### 🌳 Cuadro Parámetros (fx): qué es cada columna

- **Parámetros del modelo**: los crea Inventor al acotar (d0, d1, d2...). Puedes renombrarlos.
- **Parámetros de usuario**: los creas tú para gobernar el diseño (L, Anc, esp).
- **Parámetros de referencia**: cotas conducidas; solo lectura.
- **Parámetros vinculados**: vienen de un Excel o de otra pieza (derivada).
- **Columnas**: cada fila es un parámetro.
  - ↳ **Nombre**: sin espacios; evita nombres de unidades (A, Lb, dag, Wb, m, s, e).
  - ↳ **Unidad / Tipo**: mm, deg, ul (sin unidad, para cantidades), texto o verdadero/falso.
  - ↳ **Ecuación**: número o fórmula: `L/2 - mx`, `ceil(L/100)`.
  - ↳ **Valor nominal**: resultado calculado.
  - ↳ **Tolerancia**: nominal, superior, inferior o media; el modelo se puede regenerar en cualquiera.
  - ↳ **Clave**: lo marca como importante (filtros, iLogic, piezas derivadas).
  - ↳ **Exportar**: lo convierte en iProperty personalizada (sale en la lista de piezas y cajetín).
  - ↳ **Comentario**: explica la regla de diseño.
- **Añadir numérico / texto / verdadero-falso**: crea un parámetro de usuario de ese tipo.
- **Vincular**: conecta una hoja de Excel (ver más abajo).
- **Lista multivalor**: clic derecho en un parámetro > Hacer multivalor: aparece una lista desplegable de valores permitidos.
- **Filtro**: ver todos, solo clave, solo usados, renombrados...
- **Actualizar inmediatamente**: recalcula mientras editas.
- **Purgar no utilizados**: borra parámetros que nadie usa.

1. **Administrar › Parámetros** (icono *fx*, también en la barra rápida).
2. Clic en **Añadir numérico**. Escribe nombre, unidad (mm, deg, ul = sin unidad) y la **ecuación** (puede usar otros parámetros: `L/2 - mx`).
3. Marca **Clave** para los parámetros que controlan el producto (aparecen filtrados y en iLogic) y **Exportar** para convertirlos en iProperty personalizada (útil en lista de piezas).
4. Usa la columna **Comentario** para dejar la regla de diseño escrita.
5. Al acotar en un boceto, escribe el nombre del parámetro en lugar del número.

![Diálogo de parámetros](../img/01_02_dialogo_parametros.jpg)

*Parámetros de la base: L=200, Anc=120, esp=12, mx=20, d_ag=11, nag=2, D_boss=70, H_boss=55, d_eje=35, r_f=5.*

> [!WARNING]
> **Nombres que Inventor rechaza**
>
> En el proyecto, `A` (amperio), `dag` (decagramo), `Lb` (libra) y `Wb` (weber) dieron error porque coinciden con unidades. Usa nombres con guion bajo o más largos: `Anc`, `d_ag`, `L_b`.

Funciones útiles en ecuaciones: `ceil()`, `floor()`, `round()`, `max()`, `min()`, `sqrt()`, `sin()` (en grados con unidad), `isolate(expr; mm; ul)` para quitar unidades. Para recuentos de patrón usa unidad `ul`.

<a id="m-boceto"></a>

## Boceto totalmente restringido `probado`

#### 🌳 Pestaña Boceto: herramientas de dibujo (panel Crear)

- **Línea (Line, L)**: dibuja segmentos encadenados. Arrastrando desde el final de una línea sale un arco tangente sin cambiar de comando.
- **Círculo (Circle)**: círculos.
  - ↳ **Centro**: clic en el centro y otro en el radio.
  - ↳ **Tangente**: círculo tangente a tres líneas.
- **Arco (Arc)**: arcos.
  - ↳ **Tres puntos**: inicio, fin y un punto del arco.
  - ↳ **Tangente**: arranca tangente a una línea existente.
  - ↳ **Punto central**: centro, inicio y fin.
- **Rectángulo (Rectangle)**: rectángulos.
  - ↳ **Dos puntos**: esquina opuesta a esquina, alineado a los ejes.
  - ↳ **Tres puntos**: inclinado.
  - ↳ **Dos puntos centro / tres puntos centro**: desde el centro (ideal para piezas simétricas respecto al origen).
- **Ranura (Slot)**: agujeros alargados (colisos) en un solo paso: centro a centro, total, punto central, arco.
- **Spline**: curva suave libre.
  - ↳ **Interpolación**: pasa por los puntos que marcas.
  - ↳ **Vértice de control**: los puntos tiran de la curva como imanes; mejor calidad de superficie.
- **Elipse**: centro, eje mayor y eje menor.
- **Punto (Point)**: puntos sueltos. En Inventor sirven como centro de agujero automático.
- **Polígono**: polígonos regulares inscritos o circunscritos (tuercas hexagonales).
- **Texto**: texto para grabados y repujados. Texto geométrico sigue un arco o línea.
- **Empalme y chaflán 2D**: redondea o achaflana esquinas del boceto (mejor hacerlo en 3D salvo casos concretos).
- **Proyectar geometría (Project Geometry)**: trae al boceto aristas, ejes o el punto de origen de otras partes del modelo. Clave para que el boceto quede amarrado al resto.
  - ↳ **Proyectar geometría**: aristas y vértices elegidos.
  - ↳ **Proyectar aristas de corte**: el contorno donde el plano de boceto corta la pieza.
  - ↳ **Proyectar en superficie 3D**: envuelve curvas sobre una cara curva.
  - ↳ **Proyectar DWG**: geometría de un dibujo 2D.
- **Formato**: tipo de línea.
  - ↳ **Construcción**: líneas auxiliares que no crean sólido (líneas de guía).
  - ↳ **Línea de centro**: eje de revolución; al acotar a ella sale la cota de diámetro automáticamente.
  - ↳ **Punto central**: convierte un punto en centro de agujero.
  - ↳ **Cota de conducción / conducida**: conducción gobierna la geometría; conducida solo informa (entre paréntesis).

#### 🌳 Pestaña Boceto: modificar, patrón y restricciones

- **Modificar**: editar lo dibujado.
  - ↳ **Mover / Copiar / Girar**: desplaza o rota geometría con punto base.
  - ↳ **Recortar (Trim)**: borra el tramo de línea entre intersecciones (pasa el cursor por encima y clic).
  - ↳ **Extender (Extend)**: alarga una línea hasta la siguiente.
  - ↳ **Partir (Split)**: corta una línea en dos en una intersección.
  - ↳ **Desfase (Offset)**: copia paralela de un contorno a una distancia (paredes de espesor constante).
  - ↳ **Escala / Estirar**: cambia tamaño de la geometría seleccionada.
- **Patrón**: repetir geometría del boceto.
  - ↳ **Rectangular**: filas y columnas.
  - ↳ **Circular**: alrededor de un punto.
  - ↳ **Simetría (Mirror)**: refleja respecto a una línea y añade restricción simétrica.
- **Restringir (Constrain)**: reglas geométricas que fijan la forma sin medidas.
  - ↳ **Coincidente**: dos puntos juntos o un punto sobre una curva.
  - ↳ **Colineal**: dos líneas sobre la misma recta.
  - ↳ **Concéntrica**: arcos o círculos con el mismo centro.
  - ↳ **Fija**: bloquea la posición (úsala poco; mejor acotar al origen).
  - ↳ **Paralela / Perpendicular**: entre líneas.
  - ↳ **Horizontal / Vertical**: respecto a los ejes del boceto.
  - ↳ **Tangente**: línea o arco que toca sin cortar.
  - ↳ **Suave (G2)**: tangente y además misma curvatura: transición sin "salto" visual en superficies.
  - ↳ **Simétrica**: dos elementos espejados respecto a una línea.
  - ↳ **Igual**: mismas longitudes o radios (cambias uno y cambian todos).
  - ↳ **Mostrar / Ocultar restricciones**: F8 / F9.
  - ↳ **Relajar (Relax Mode)**: deja arrastrar geometría ignorando temporalmente restricciones.
- **Cota (Dimension, D)**: un solo comando para todas las medidas: clic en una línea da su longitud, en dos líneas la distancia o ángulo, en un círculo el diámetro. Escribe un número, un nombre de parámetro o una fórmula.
- **Cotas automáticas y restricciones (Automatic Dimensions)**: rellena lo que falta para dejar el boceto totalmente restringido.
- **Insertar**: imagen, puntos desde Excel, archivo DWG/ACAD.
- **Formato / Mostrar formato**: color y tipo de línea del boceto.
- **Terminar boceto (Finish Sketch)**: vuelve al 3D. Barra de estado: "Totalmente restringido" o "Faltan N cotas".

1. **Modelo 3D › Iniciar boceto 2D** (tecla **S**) y elige el plano XY.
2. **Boceto › Proyectar geometría** sobre el punto central del origen.
3. Dibuja un **Rectángulo** de dos puntos (o centrado). No te preocupes por las medidas.
4. **Boceto › Cota** (tecla **D**): ancho = `L`, alto = `Anc`, y desde el origen a los lados `L/2` y `Anc/2`.
5. Abajo a la derecha la barra de estado debe decir **Totalmente restringido**. Las líneas pasan de verde a negro/azul oscuro (según el tema).
6. **Terminar boceto** (o clic derecho › Aceptar).

![Boceto restringido](../img/01_03_boceto_restringido.jpg)

*Las cotas muestran `fx:` porque están ligadas a parámetros. F8 muestra restricciones geométricas, F9 las oculta.*

> [!TIP]
> **Restricciones geométricas que más se usan**
>
> Coincidente, colineal, concéntrica, fija, paralela, perpendicular, horizontal, vertical, tangente, **suave G2**, simétrica e igual. Con *Relajar* (barra de estado) puedes arrastrar geometría sobre-restringida temporalmente.

<a id="m-operaciones"></a>

## Extrusión, agujero, patrón, empalme y chaflán `probado`

#### 🌳 Extrusión (Extrude, E): todas las opciones

- **Extrusión**: convierte un perfil 2D cerrado en sólido empujándolo en línea recta.
  - ↳ **Entrada**: qué se extruye.
    - ↳ *Perfiles*: regiones cerradas del boceto. Clic en varias para extruir varias a la vez.
    - ↳ *De (From)*: cara o plano desde donde empieza (por defecto el plano del boceto).
  - ↳ **Comportamiento**: hasta dónde llega.
    - ↳ *Dirección*: normal, inversa, simétrica (mitad a cada lado) o asimétrica (dos distancias).
    - ↳ *Distancia*: medida fija o parámetro.
    - ↳ *Hasta*: hasta una cara o vértice elegido.
    - ↳ *Hasta siguiente*: hasta la primera cara que encuentra.
    - ↳ *Pasante (Through All)*: atraviesa todo el sólido (típico de cortes).
    - ↳ *Entre*: entre dos caras.
  - ↳ **Salida**: qué hace con el sólido existente.
    - ↳ *Unir (Join)*: suma material.
    - ↳ *Cortar (Cut)*: quita material.
    - ↳ *Intersecar*: deja solo la parte común.
    - ↳ *Nuevo sólido*: crea un cuerpo aparte (multicuerpo).
    - ↳ *Sólido / Superficie*: sale sólido o solo una superficie sin espesor.
  - ↳ **Propiedades avanzadas**: detalles.
    - ↳ *Ahusamiento (Taper)*: ángulo de inclinación de las paredes (desmoldeo de piezas fundidas o inyectadas).
    - ↳ *Solución óptima*: cuando hay varias soluciones, la menor.
    - ↳ *iMate*: crea un punto de unión automático para ensambles.
  - ↳ **Botón + verde**: aplica y deja el comando abierto para otra extrusión.

#### 🌳 Panel Crear: el resto de operaciones de sólido

- **Revolución (Revolve, R)**: gira un perfil alrededor de un eje: ejes, poleas, bridas.
  - ↳ **Perfil**: región cerrada a un lado del eje.
  - ↳ **Eje**: línea del boceto (mejor línea de centro) o eje de trabajo.
  - ↳ **Extensión**: completo (360°), ángulo, hasta, entre.
- **Barrido (Sweep)**: desplaza un perfil a lo largo de una trayectoria: tubos doblados, asas, juntas tórica.
  - ↳ **Perfil**: sección (perpendicular a la trayectoria en su inicio).
  - ↳ **Trayectoria**: curva 2D o 3D abierta o cerrada.
  - ↳ **Orientación**: trayectoria (el perfil gira con la curva), paralela fija, o guiado por un carril / superficie.
  - ↳ **Ahusamiento y torsión**: la sección se estrecha o gira a lo largo.
- **Solevación (Loft)**: une dos o más secciones distintas con una forma suave: transiciones rectángulo-círculo, cascos.
  - ↳ **Secciones**: perfiles en planos distintos (en orden).
  - ↳ **Carriles**: curvas guía que controlan la forma entre secciones.
  - ↳ **Línea central**: una curva central guía la transición.
  - ↳ **Condiciones**: en cada extremo libre, tangente o suave (G2) con caras vecinas; con ángulo y peso.
  - ↳ **Transición**: asignación de puntos entre secciones para evitar torsiones.
- **Bobina (Coil)**: hélices: muelles, roscas reales, serpentines.
  - ↳ **Tipo**: paso y revolución, revolución y altura, paso y altura, espiral.
  - ↳ **Extremos**: natural o plano (muelles rectificados).
- **Repujado (Emboss)**: texto o forma en relieve o grabada sobre una cara, incluso curva.
- **Calcomanía (Decal)**: pega una imagen (logo) sobre una cara.
- **Derivar (Derive)**: trae otra pieza o ensamble como cuerpo base (ver más abajo).
- **Importar**: abre STEP, IGES, SAT o archivos de otros CAD como base.
- **Nervio (Rib)**: nervios de refuerzo a partir de una sola línea abierta; calcula solo hasta dónde llegar.
- **Desbobinar (Unwrap)**: aplana una superficie curva (etiquetas, piezas de tela o cuero).

#### 🌳 Panel Modificar

- **Agujero (Hole, H)**: agujeros normalizados.
  - ↳ **Posición**: desde puntos de boceto, en una cara con dos aristas de referencia, concéntrico a una arista circular, o en un punto.
  - ↳ **Tipo**: simple, holgura (para tornillo según norma), roscado, cónico (rosca de tubería).
  - ↳ **Asiento**: ninguno, escariado (counterbore, cabeza cilíndrica), refrentado (spotface) o avellanado (countersink, cabeza cónica).
  - ↳ **Comportamiento**: distancia, pasante, hasta; punta plana o en ángulo (118°).
  - ↳ **Rosca**: norma (ISO métrica), tamaño, paso, clase, mano derecha o izquierda, rosca completa.
  - ↳ **Holgura**: norma del tornillo, tipo de sujeción y ajuste (cerrado, normal, holgado).
  - ↳ **iMate y operación de agujero**: sirve después para tablas de agujeros y notas automáticas en el plano.
- **Empalme (Fillet)**: redondea aristas.
  - ↳ **Arista**: radio constante, variable (diferentes radios a lo largo) o retroceso (en esquinas donde se juntan 3 aristas).
    - ↳ *Seleccionar modo*: arista, bucle (contorno de una cara) u operación (todas las aristas de una operación).
    - ↳ *Tipo de transición*: suave (G2) o tangente (G1).
  - ↳ **Cara**: empalme entre dos caras que no comparten arista.
  - ↳ **Completo**: redondea entera una cara central entre dos laterales (puntas de nervios).
- **Chaflán (Chamfer)**: achaflana aristas: distancia, distancia y ángulo, o dos distancias.
- **Vaciado (Shell)**: vacía un sólido dejando paredes de espesor uniforme: cajas, carcasas.
  - ↳ **Eliminar caras**: las caras abiertas.
  - ↳ **Espesor**: interior, exterior o ambos lados.
  - ↳ **Espesor único**: caras con otro espesor.
- **Inclinación de cara (Face Draft)**: inclina caras existentes para desmoldeo: dirección de desmoldeo, caras y ángulo.
- **Rosca (Thread)**: rosca cosmética (dibujo de rosca en una cara cilíndrica, sin modelar los hilos). Ligera y sale bien en planos.
- **Partir (Split)**: corta caras o el sólido con un plano o superficie; puede quitar un lado o crear dos cuerpos.
- **Combinar (Combine)**: operaciones booleanas entre cuerpos: unir, cortar, intersecar. Opción conservar herramienta.
- **Mover cuerpos (Move Bodies)**: traslada o gira cuerpos dentro de la pieza.
- **Engrosar / Desfase (Thicken/Offset)**: da espesor a una superficie o desplaza caras.
- **Mover cara / Sustituir cara / Eliminar cara**: editar modelos importados sin historia (modelado directo).
- **Copiar objeto**: copia caras o cuerpos como superficie o sólido.
- **Escala**: escala uniforme o no uniforme de un cuerpo.
- **Directo (Direct Edit)**: mueve, gira o escala caras arrastrando, ideal para STEP importados.

#### 🌳 Patrón y Trabajo (planos, ejes, puntos)

- **Patrón rectangular**: repite operaciones o cuerpos en una o dos direcciones.
  - ↳ **Operaciones / cuerpos**: qué se repite.
  - ↳ **Dirección 1 / 2**: arista, eje o plano; recuento y separación (o longitud total con "Distancia").
  - ↳ **Ocurrencia inicial**: punto de arranque distinto.
  - ↳ **Método de cálculo**: optimizado (rápido, copias idénticas), idéntico (mismo final), ajustar (cada copia se recalcula contra la geometría: necesario si las copias terminan en caras distintas).
- **Patrón circular**: alrededor de un eje: recuento, ángulo total, en medio plano o simétrico.
- **Patrón de boceto**: repite en cada punto de un boceto (agujeros sin orden regular).
- **Simetría (Mirror)**: refleja operaciones o cuerpos respecto a un plano.
- **Plano de trabajo (Work Plane)**: plano auxiliar cuando no hay cara donde dibujar.
  - ↳ **Desfase desde plano**: paralelo a una distancia.
  - ↳ **Ángulo con plano alrededor de arista**: plano girado.
  - ↳ **Tangente a superficie**: tocando un cilindro.
  - ↳ **Plano medio entre dos planos**: plano de simetría.
  - ↳ **Normal a curva en punto**: para perfiles de barrido.
  - ↳ **Tres puntos / dos aristas coplanares**: planos libres.
- **Eje de trabajo (Work Axis)**: eje por una cara cilíndrica, dos puntos, intersección de dos planos o normal a un plano por un punto.
- **Punto de trabajo (Work Point)**: en vértices, intersecciones o centros de bucle.
- **SCU (UCS)**: sistema de coordenadas de usuario: un origen propio para referenciar operaciones.

### Extrusión

1. **Modelo 3D › Extrusión** (tecla **E**). Si hay un solo perfil cerrado, se selecciona solo.
2. **Comportamiento**: dirección (normal, inversa, simétrica, asimétrica) y **Distancia A** = `esp`. Otros límites: *Hasta*, *Hasta siguiente*, *Pasante*, *Entre*.
3. **Salida**: unir, cortar, intersecar o **nuevo sólido** (multicuerpo). En *Propiedades avanzadas*: ángulo de inclinación (desmoldeo) e iMate.
4. Aceptar. Renombra la operación: `Ext_Placa`.

![Panel de extrusión](../img/01_04_dialogo_extrusion.jpg)

*Panel de propiedades de Extrusión (Inventor 2024). El **+** verde aplica y deja el comando abierto para la siguiente.*

Con la misma lógica se agregó el **alojamiento** (círculo `D_boss` extruido `H_boss` desde la cara superior) y el **corte del eje** (círculo `d_eje`, salida *Cortar*, extensión *Pasante*).

### Agujero

1. Crea un boceto en la cara superior con un **Punto** (herramienta Punto, que sirve de centro de agujero) acotado a `L/2 - mx` y `Anc/2 - mx` del origen.
2. **Modelo 3D › Agujero** (tecla **H**). Toma automáticamente los centros de agujero del boceto.
3. Tipo: **simple, holgura, roscado o cónico**; asiento: ninguno, **avellanado**, **escariado** o refrentado. Diámetro = `d_ag`, terminación **Pasante**.
4. Para tornillos estándar elige *Holgura*: Inventor calcula el diámetro según la norma (ISO, ajuste normal) y el plano podrá poner la nota de agujero automática.

![Panel de agujero](../img/01_05_dialogo_agujero.jpg)

*Panel Agujero: posición, tipo, asiento, comportamiento y la vista previa del perfil del agujero.*

### Patrón rectangular

1. **Modelo 3D › Patrón › Rectangular**. Operaciones: el agujero.
2. Dirección 1: eje X, recuento `nag`, distancia `L - 2*mx`. Dirección 2: eje Y, `nag`, `Anc - 2*mx`. Usa la flecha para invertir sentido.
3. Botón **>>**: método de cálculo (Optimizado / Idéntico / Ajustar) y orientación. Puedes suprimir ocurrencias individuales desde el navegador.

![Patrón rectangular](../img/01_06_dialogo_patron_rect.jpg)

*Patrón rectangular. También existen patrón circular, patrón por boceto (puntos sueltos) y simetría.*

### Empalme y chaflán

![Empalme](../img/01_07_dialogo_empalme.jpg)

*Empalme de arista con radio `r_f` en la base del alojamiento. Tipos: arista (constante, variable, retroceso), **cara** y **completo**. Opción *G2 suave* para continuidad de curvatura.*

![Chaflán](../img/01_08_dialogo_chaflan.jpg)

*Chaflán de 8 mm en las 4 esquinas verticales: distancia, distancia y ángulo, o dos distancias.*

![Base terminada](../img/01_09_base_terminada.jpg)

*Base terminada con 7 operaciones nombradas y sanas. Prueba: cambia `L` a 260 en fx y pulsa **Actualizar**; los agujeros se mueven solos porque dependen de `L - 2*mx`.*

<a id="m-material"></a>

## Material e iProperties `probado`

#### 🌳 iProperties: pestaña por pestaña

- **General**: nombre de archivo, ubicación, fechas.
- **Resumen**: título, asunto, autor, empresa, comentarios.
- **Proyecto**: datos de ingeniería.
  - ↳ **Número de pieza**: código único (MR-001). Sale en la lista de piezas.
  - ↳ **Descripción**: texto descriptivo de la lista de piezas.
  - ↳ **Diseñador, ingeniero, revisión, proyecto**: datos para el cajetín.
  - ↳ **Coste estimado, proveedor, URL**: datos de compras.
- **Estado**: estado del diseño, revisado por, fecha de aprobación.
- **Personalizada**: campos propios (tratamiento, acabado, peso en bruto...). Pueden ser texto, número, fecha o sí/no.
- **Guardar**: miniatura del archivo.
- **Física**: propiedades de masa.
  - ↳ **Material**: el asignado.
  - ↳ **Actualizar**: recalcula masa, área, volumen.
  - ↳ **Centro de gravedad**: coordenadas X, Y, Z.
  - ↳ **Momentos de inercia principales y respecto a ejes**: para cálculos dinámicos.

1. Barra rápida (arriba): lista **Material** › Acero. La lista **Aspecto** solo cambia el color, no la masa.
2. **Archivo › iProperties**: pestaña **Proyecto** (Número de pieza MR-001, Descripción, Diseñador), **Física** (masa, centro de gravedad, inercias; pulsa Actualizar), **Personalizada** (campos propios para cajetín y BOM).
3. Las iProperties alimentan el cajetín, la lista de piezas y las reglas de iLogic: llénalas siempre.

![iProperties](../img/11_01_iproperties.jpg)

*iProperties de la base: masa calculada 3,38 kg en acero.*

<a id="m-revolucion"></a>

## Revolución, chavetero y rosca: el eje `probado`

1. Boceto en XY con el medio perfil del eje (contorno cerrado) y una línea sobre el eje X que servirá de eje de giro. Cotas: `d_pta/2`, `d_eje/2`, `d_cola/2`, `L_pta`, `L_asiento`, `L_eje`.
2. **Modelo 3D › Revolución** (tecla **R**): perfil, eje = la línea inferior, extensión **Completa** (360°) o ángulo.
3. **Chavetero**: **Plano › Desfase desde plano** el XZ a `d_pta/2` (tangente a la punta). Boceto rectangular 30 x 8 y extrusión *Cortar* 4 mm hacia dentro. (En ensambles también lo hace el Design Accelerator *Chaveta*.)
4. **Chaflán** 1 x 45° en ambos extremos.
5. **Modelo 3D › Rosca**: selecciona la cara cilíndrica, tipo *ISO Metric profile*, designación **M30x2**, clase 6g, longitud 20 mm. Es una rosca **cosmética**: aparece en el plano con su nota, pero no modela los filetes (más liviano).

![Boceto de revolución](../img/02_02_boceto_revolucion.jpg)

*Medio perfil del eje con cotas ligadas a parámetros de Excel.*

![Revolución](../img/02_03_dialogo_revolucion.jpg)

*Panel Revolución: perfil, eje y extensión.*

![Rosca](../img/02_04_dialogo_rosca.jpg)

*Panel Rosca: norma, tamaño, designación, clase, dirección y longitud.*

![Eje terminado](../img/02_05_eje_terminado.jpg)

*Eje terminado: revolución, chavetero 8x4, chaflanes y rosca M30x2.*

<a id="m-excel"></a>

## Vincular parámetros con Excel `probado`

Útil cuando varios archivos comparten medidas (diámetro de eje en la base, el eje y el rodamiento) o cuando ventas entrega una hoja con las variantes.

1. Prepara la hoja con **columna A = nombre**, **B = valor**, **C = unidad**, **D = comentario**. Si hay encabezado, los datos empiezan en A2.
2. **Administrar › Parámetros › Vincular** y elige el .xlsx. En **Celda inicial** pon A2. Marca *Vincular* (si eliges *Incrustar* se copia dentro del archivo y ya no se actualiza).
3. Los parámetros aparecen en un grupo con el nombre del archivo: se usan igual que los de usuario, pero solo se cambian desde Excel.
4. Tras editar la hoja: **Actualizar** en Inventor (o **Administrar › Actualizar**).

![Parámetros vinculados a Excel](../img/02_01_parametros_excel.jpg)

*Arriba el grupo vinculado `parametros_reductor.xlsx` (d_eje, L_eje, d_pta); abajo parámetros de usuario que usan esos valores (`d_cola = d_eje - 5 mm`).*

> [!WARNING]
> **Error real**
>
> La primera hoja tenía el comentario en la columna C y los valores como texto "35 mm": Inventor importó cero parámetros sin avisar. La columna C es **siempre la unidad**.

<a id="m-estados"></a>

## Estados de modelo `probado`

#### 🌳 Estados de modelo (Model States)

- **Estado maestro**: el estado original; siempre existe.
- **Nuevo estado**: clic derecho en Estados del modelo > Nuevo. Hereda todo del activo.
- **Qué puede cambiar en un estado**: todo lo siguiente es independiente por estado.
  - ↳ **Supresión de operaciones**: una versión con agujeros, otra sin ellos.
  - ↳ **Valores de parámetros**: largo 50 / 80 / 120.
  - ↳ **iProperties**: número de pieza distinto por variante.
  - ↳ **Material**: versión en acero y en aluminio.
- **Tabla (Edit via Spreadsheet)**: clic derecho > Editar mediante hoja de cálculo: todos los estados en un Excel interno, filas = estados, columnas = parámetros y supresiones.
- **Ámbito de edición**: al editar, "este estado" o "todos los estados".
- **Estado de sustitución (en ensambles)**: versión simplificada de un ensamble pesado.
- **Usos típicos**: variantes de producto, estado "FEA" sin detalles, estado "Fabricación" antes del mecanizado, estado "Fundición".

Sustituyen a iParts y niveles de detalle (desde 2022): un mismo archivo guarda variantes con distintos valores de parámetros, operaciones suprimidas, iProperties y materiales.

1. En el navegador, expande **Estados del modelo** › clic derecho › **Nuevo**. Nómbralo (`Punta_Larga_80`).
2. Doble clic para activarlo. Abre fx y cambia `L_pta` a 80 mm. El cambio queda solo en ese estado; un lápiz junto al nombre indica qué estado se edita.
3. Para editar todos a la vez cambia el ámbito de edición a **Todos los estados** (icono junto al nombre).
4. Clic derecho en Estados del modelo › **Editar mediante hoja de cálculo** para gestionar muchas variantes en Excel.
5. En el ensamble y en el plano eliges qué estado mostrar (clic derecho en el componente o en las propiedades de la vista).

![Estado de modelo](../img/02_07_estado_modelo_largo.jpg)

*Estado `Punta_Larga_80` activo: misma longitud total, punta más larga.*

> [!TIP]
> **Limitación encontrada**
>
> Un parámetro que viene de Excel no se puede variar por estado de modelo (el valor lo manda la hoja). Varía parámetros de usuario.

<a id="m-multicuerpo"></a>

## Multicuerpo y Crear componentes `probado`

#### 🌳 Crear componentes (Make Components)

- **Selección de cuerpos**: qué cuerpos de la pieza multicuerpo pasan a ser piezas.
- **Ensamble de destino**: nuevo .iam o insertar en uno existente.
- **Nombres de componente**: nombre y carpeta de cada pieza nueva.
- **Plantilla**: pieza normal o de chapa.
- **Estructura de lista de materiales**: normal, comprado, fantasma...
- **Insertar componentes en el ensamble de destino**: colocarlos en su posición, fijos.
- **Resultado**: cada pieza nueva es una derivada del multicuerpo: si cambias el original, se actualizan todas.

1. Modela varias piezas dentro de un mismo .ipt usando **Salida › Nuevo sólido** en la extrusión. En el esqueleto se crearon `Carcasa` y `Tapa` (renómbralos en la carpeta *Cuerpos sólidos*).
2. Las operaciones posteriores preguntan a qué cuerpo afectan (Vaciado, Empalme, Combinar, Dividir).
3. **Administrar › Crear componentes**: selecciona los cuerpos, define nombre de ensamble destino, plantillas y ubicación. Cada cuerpo se convierte en una pieza derivada ligada al original y se crea un ensamble con ellas en posición.
4. **Modelo 3D › Combinar** une, resta o interseca cuerpos; **Dividir** parte un cuerpo con un plano o superficie.

![Multicuerpo](../img/03_01_esqueleto_multicuerpo.jpg)

*Esqueleto con dos cuerpos sólidos y la carcasa vaciada (6 mm, cara de junta abierta).*

![Crear componentes](../img/03_05_dialogo_crear_componentes.jpg)

*Crear componentes: selección de cuerpos, ensamble destino y plantillas.*

![Vaciado](../img/03_03_dialogo_vaciado.jpg)

*Vaciado: caras a eliminar, espesor, dirección (interior, exterior, ambas) y espesores únicos por cara.*

![Cinta Administrar](../img/03_04_cinta_administrar_crear_componentes.jpg)

*Derivar y Crear componentes están en la pestaña Administrar, grupo Diseño.*

<a id="m-derivar"></a>

## Derivar y esqueletos maestros `probado`

#### 🌳 Derivar componente (Derive)

- **Archivo de origen**: pieza o ensamble del que se toma la geometría.
- **Estilo de derivación**: cómo se trae.
  - ↳ **Un único sólido**: une todo en un cuerpo.
  - ↳ **Mantener cuerpos sólidos**: conserva cada cuerpo por separado.
  - ↳ **Superficies**: trae caras como superficies (referencia).
- **Lista de contenido**: árbol con casillas.
  - ↳ **Cuerpos sólidos**: incluir, excluir o restar cada cuerpo.
  - ↳ **Bocetos, operaciones de trabajo**: traer planos y bocetos del esqueleto.
  - ↳ **Parámetros**: traer parámetros (aparecen como vinculados).
  - ↳ **iMates**: puntos de unión.
- **Escala**: factor de escala (útil para moldes con contracción).
- **Simetría**: deriva la versión espejo (pieza izquierda a partir de la derecha).
- **Estado de modelo**: qué estado del origen usar.
- **Romper vínculo**: deja la pieza independiente (ya no se actualiza).

1. Pieza nueva vacía › **Administrar › Derivar** › elige `MR-000_Esqueleto.ipt`.
2. En el diálogo marca solo lo que quieres traer: el cuerpo **Tapa**, los parámetros `Lc`, `Wc`, `h_tapa`, bocetos o planos de trabajo. Opciones: un cuerpo sólido, cuerpos separados, superficies o reducir (shrinkwrap); escala y simetría.
3. Aceptar. La pieza derivada queda vinculada: si cambias el esqueleto, la tapa se actualiza (aparece un rayo amarillo de "actualizar").
4. Añade operaciones propias encima (agujeros de tornillo, juntas). Para cortar el vínculo: clic derecho en el componente derivado › **Romper vínculo** o **Suprimir vínculo**.

![Derivar](../img/03_06_dialogo_derivar_abrir.jpg)

*Primer paso de Derivar: elegir el archivo origen.*

![Tapa derivada](../img/03_07_pieza_derivada_tapa.jpg)

*MR-003_Tapa: solo el cuerpo Tapa y tres parámetros vinculados.*

> [!TIP]
> **Esqueleto maestro, en una frase**
>
> Una sola pieza contiene las medidas que importan (bocetos de layout, planos, parámetros clave); todas las demás piezas las derivan. Cambias el esqueleto y cambia el producto entero sin restricciones de ensamble frágiles.

<a id="m-superficies"></a>

## Superficies: solevación, parche y coser `probado`

#### 🌳 Superficies: panel Superficie

- **Superficie de extrusión, revolución, barrido, solevación**: las mismas operaciones de sólido con salida "Superficie".
- **Parche (Patch)**: rellena un contorno cerrado de aristas con una superficie; condiciones de borde libre, tangente o suave.
- **Coser (Stitch)**: une superficies que se tocan en sus bordes en una sola; si cierran un volumen se convierten en sólido.
  - ↳ **Tolerancia máxima**: hueco máximo que se puede cerrar.
  - ↳ **Mantener como superficie**: no convertir a sólido.
- **Esculpir (Sculpt)**: añade o quita material del sólido usando superficies como límites.
- **Recortar superficie (Trim Surface)**: corta una superficie con otra o con curvas.
- **Alargar superficie (Extend)**: prolonga los bordes, natural o lineal.
- **Superficie reglada (Ruled Surface)**: paredes a partir de aristas: normal, tangente o en una dirección (superficies de partición de molde).
- **Superficie delimitada (Boundary Patch)**: superficie plana desde un contorno.
- **Sustituir cara (Replace Face)**: cambia una cara del sólido por una superficie.
- **Engrosar / Desfase**: da espesor a superficies.
- **Reparar cuerpos (Repair Bodies)**: entorno para arreglar geometría importada rota (huecos, caras inválidas).
- **Ajustar malla (Fit Mesh Face)**: crea superficies a partir de una malla escaneada.

1. Dos bocetos en planos paralelos (rectángulo 80x60 en XY y círculo Ø50 a 100 mm).
2. **Modelo 3D › Solevación**: selecciona las secciones en orden, **Salida = Superficie**. Pestañas: *Curvas* (secciones y rieles o línea central), *Condiciones* (libre, tangente, suave G2, ángulo y peso en cada extremo), *Transición* (emparejar puntos entre secciones para controlar el giro).
3. **Superficie › Parche** (Parche de contorno): selecciona el contorno abierto de cada extremo. Condición de contorno tangente o suave cuando parcheas sobre superficies curvas.
4. **Superficie › Coser**: selecciona todas las superficies. Si cierran un volumen, el resultado es un **sólido**. Usa *Buscar aristas restantes* para ver huecos y ajusta la tolerancia.
5. **Esculpir** (Superficie › Esculpir): añade o quita material de un sólido usando superficies como límites. **Engrosar/Desfase**: da espesor a una superficie o la desfasa.

![Solevación](../img/04_01_solevacion_superficie.jpg)

*Solevación como superficie abierta.*

![Diálogo solevación](../img/04_02_dialogo_solevacion.jpg)

*Diálogo Solevación: Curvas, Condiciones y Transición.*

![Parche](../img/04_03_dialogo_parche.jpg)

*Parche de contorno.*

![Coser](../img/04_04_dialogo_coser.jpg)

*Coser superficies, con tolerancia y análisis de aristas libres.*

![Engrosar](../img/04_13_dialogo_engrosar.jpg)

*Engrosar/Desfase.*

![Sólido cosido](../img/04_05_solido_cosido.jpg)

*La tolva ya es sólida (carpeta Cuerpos sólidos) y las superficies quedan ocultas.*

<a id="m-continuidad"></a>

## Continuidad tangente (G1), de curvatura (G2) y barrido `probado`

**G0**: las curvas se tocan. **G1**: además comparten tangente (no hay quiebre, pero el reflejo salta). **G2**: además comparten curvatura (el reflejo fluye; exigido en piezas visibles, moldes y fluidos).

1. Boceto en XZ: línea, **Spline** (interpolación) y otra línea.
2. Restricción **Tangente** = G1, o **Suave (G2)** entre spline y cada línea (Boceto › Restringir › icono de G2).
3. Clic derecho en la spline › **Mostrar curvatura**: el peine debe empezar en cero junto a la línea si es G2.
4. Plano normal a la trayectoria en su inicio (**Plano › Normal a curva en punto**) y boceto con un círculo Ø20.
5. **Modelo 3D › Barrido**: perfil, trayectoria, orientación (fija o *paralela a trayectoria*). Tipo **Trayectoria y riel guía** para controlar el giro o la escala del perfil; **Trayectoria y superficie guía** para mantener el perfil normal a una superficie.

![Trayectoria G2](../img/04_06_trayectoria_g2.jpg)

*Trayectoria con restricciones suaves (G2).*

![Resultado superficies](../img/04_08_superficies_resultado.jpg)

*Mango barrido y tolva cosida.*

<a id="m-analisis"></a>

## Análisis de cebra, curvatura y ángulo de salida `probado`

#### 🌳 Pestaña Inspeccionar: análisis de calidad

- **Medir (Measure)**: distancia, ángulo, bucle, área, región. Mide entre lo que selecciones.
- **Región (Region Properties)**: área, perímetro e inercias de un boceto.
- **Cebra (Zebra)**: rayas reflejadas sobre las caras; si las rayas se quiebran en una arista no hay tangencia, si se doblan bruscamente no hay curvatura continua.
  - ↳ **Dirección**: horizontal, vertical o radial.
  - ↳ **Grosor y opacidad**: aspecto de las rayas.
  - ↳ **Calidad**: baja a alta.
- **Ángulo de salida (Draft)**: colorea caras según su inclinación respecto a una dirección de desmoldeo; muestra caras sin salida.
- **Curvatura (Curvature)**: dibuja "peines" perpendiculares a las aristas; el peine debe ser continuo y sin saltos.
- **Superficie (Gaussian)**: mapa de colores de curvatura gaussiana: detecta zonas planas, abolladuras.
- **Sección (Cross Section)**: corte en vivo con espesor mínimo y máximo de pared.
- **Interferencia**: en ensambles; piezas que se atraviesan.
- **Comprobación de continuidad**: entre superficies cosidas.

**Inspeccionar › Cebra / Curvatura / Ángulo de salida / Gaussiano / Sección transversal**. Las bandas de cebra continuas confirman G2; si se quiebran hay G1; si saltan hay G0.

![Inspeccionar](../img/04_16_pestana_inspeccionar.jpg)

*Pestaña Inspeccionar: medir, propiedades físicas, análisis.*

![Curvatura](../img/04_11_dialogo_curvatura.jpg)

*Análisis de curvatura (peines sobre caras).*

![Ángulo de salida](../img/04_10_dialogo_angulo_salida.jpg)

*Análisis de ángulo de salida para piezas moldeadas o fundidas.*

![Gaussiano](../img/04_12_dialogo_gaussiana.jpg)

*Curvatura gaussiana.*

<a id="m-formalibre"></a>

## Forma libre (T-Splines)

#### 🌳 Forma libre (Freeform / T-Splines)

- **Primitivas**: punto de partida de la forma.
  - ↳ **Caja, Plano, Cilindro, Esfera, Toroide, Quadball**: con número de caras en cada dirección (más caras = más control, pero más pesado).
  - ↳ **Cara**: dibujar caras sueltas.
  - ↳ **Convertir**: transforma una cara o sólido en forma libre.
- **Editar forma (Edit Form)**: arrastra caras, aristas o vértices con el manipulador (mover, girar, escalar). Con Alt+arrastrar extruye caras nuevas.
- **Subdividir**: divide caras para tener más control local.
- **Insertar arista / punto**: añade líneas de control.
- **Pliegue / Desplegar (Crease)**: arista viva o suave.
- **Puente (Bridge)**: une dos grupos de caras con un tubo.
- **Rellenar agujero / Eliminar**: cierra huecos o quita caras.
- **Simetría**: edición espejo automática.
- **Alinear / Coincidir arista**: pega el borde de la forma a una arista existente con continuidad.
- **Grosor**: da espesor a la forma.
- **Modos de visualización**: caja (ver la jaula de control) o suave.
- **Terminar forma libre**: la forma se convierte en cuerpo sólido o superficie del historial.

1. **Modelo 3D › Forma libre** › primitiva (Caja, Plano, Cilindro, Esfera, Toroide, Bola cuadrada) o **Cara**.
2. Define tamaño, número de caras y simetría (importante: activa simetría desde el inicio).
3. Al aceptar entras en el entorno **Forma libre**: **Editar forma** (mover caras, aristas, vértices con el manipulador; Alt+arrastrar extruye), **Insertar arista**, **Subdividir**, **Puente**, **Pliegue/Despliegue**, **Soldar vértices**, **Alinear** a geometría existente, **Engrosar**.
4. Usa caja de visualización (Ctrl+1/2/3) para alternar suave y caja de control.
5. **Terminar forma libre**: el resultado es un sólido o superficie normal sobre el que puedes seguir con operaciones paramétricas.

![Pestaña Forma libre](../img/04_14_pestana_forma_libre.jpg)

*Herramientas de Forma libre.*

![Caja de forma libre](../img/04_15_forma_libre_caja.jpg)

*Creación de una caja de forma libre: longitud, anchura, altura, caras y simetría.*

---

[← 0. Preparación: antes de dibujar la primera línea](01_preparacion.md) · [🏠 Índice](../README.md) · [2. Chapa, estructuras, tuberías y Design Accelerator →](03_especiales.md)
