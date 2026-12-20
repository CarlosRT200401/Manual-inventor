[← 2. Chapa, estructuras, tuberías y Design Accelerator](03_especiales.md) · [🏠 Índice](../README.md) · [4. Automatización y estandarización →](05_automatizacion.md)

<a id="ensambles"></a>

# 3. Ensambles complejos y rendimiento

**En este módulo:** [Colocar y fijar componentes `probado`](#a-colocar) · [Uniones (Joints) `probado`](#a-uniones) · [Restricciones: estándar, movimiento, transicional y conducir `probado`](#a-restricciones) · [Diagnóstico de restricciones en conflicto `probado`](#a-conflictos) · [Diseño Top-Down con pieza maestra y piezas adaptativas](#a-topdown) · [Estados de modelo y vistas de diseño `probado`](#a-estados) · [Interferencias y gestión de grandes ensambles `probado`](#a-grandes) · [Lista de materiales (BOM) `probado`](#a-bom) · [Presentaciones (.ipn): despieces y animaciones de montaje](#a-presentacion)

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> Un **ensamble** (.iam) junta piezas y define cómo se tocan y cómo se mueven entre sí, igual que en la máquina real. Aquí aprendes a colocar componentes, fijar el primero, unirlos con **uniones** (la forma moderna, un clic por relación) o con **restricciones** clásicas, a dar movimiento (giro del eje, engranajes que arrastran), a detectar **piezas en conflicto** y **choques**, a diseñar de arriba hacia abajo (**top-down**) con un esqueleto maestro, a crear variantes con estados de modelo y vistas de diseño, a mantener rápidos los ensambles grandes y a sacar la **lista de materiales**. También verás las **presentaciones** (.ipn) para despieces animados.
>
> Al terminar tendrás el reductor completo montado, moviéndose, sin interferencias, con su lista de materiales y su vista explosionada.

<a id="a-colocar"></a>

## Colocar y fijar componentes `probado`

#### 🌳 Pestaña Ensamblar: panel Componente

- **Colocar (Place, P)**: inserta una pieza o subensamble existente. Clic derecho > Colocar fijo en el origen para el primero.
  - ↳ **Colocar desde el Centro de contenido**: tornillería y perfiles normalizados.
  - ↳ **Colocar componentes importados**: STEP, SolidWorks, Creo, CATIA... (AnyCAD: se pueden mantener vinculados al original).
  - ↳ **Colocar desde Vault / desde Fusion**: según los complementos.
- **Crear (Create)**: crea una pieza nueva dentro del ensamble (in situ), dibujando sobre las caras de las otras piezas.
- **Patrón (Pattern)**: repite componentes.
  - ↳ **Asociativo**: sigue un patrón de operación de una pieza (un tornillo en cada agujero del patrón).
  - ↳ **Rectangular / circular**: filas o alrededor de un eje.
- **Simetría (Mirror)**: crea la versión espejo de componentes (archivos nuevos para piezas asimétricas).
- **Copiar (Copy)**: copia componentes como archivos nuevos independientes.
- **Sustituir (Replace)**: cambia un componente por otro manteniendo restricciones cuando la geometría se parece.
- **Fijar / Liberar (Grounded)**: un componente fijo no se mueve; al menos uno debe estarlo.
- **Mover / Girar libre**: mover a mano (respeta restricciones si existen al soltar; usa clic derecho > Mover libre para ignorarlas temporalmente).
- **Activar / Editar**: doble clic en una pieza para editarla dentro del ensamble; el resto se ve transparente.
- **Hacer adaptativo**: la pieza toma su tamaño de la geometría de otras (ver Top-Down).

1. **Archivo › Nuevo › Standard (mm).iam** y guarda (`MR-100_Reductor.iam`) antes de seguir.
2. **Ensamblar › Insertar** (tecla **P**). Para el primero: clic derecho › **Colocar fijo en el origen**: queda **fijo** (chincheta) y alineado con el origen.
3. Inserta el resto en cualquier sitio; clic derecho permite girar 90° antes de colocar.
4. Desplazamiento libre y Rotación libre mueven sin restringir (útil para separar antes de unir).

![Componentes colocados](../img/06_01_componentes_colocados.jpg)

*Base fija y el resto de componentes sueltos.*

<a id="a-uniones"></a>

## Uniones (Joints) `probado`

#### 🌳 Unión (Joint, J): cada tipo

- **Automática**: Inventor deduce el tipo según las caras elegidas.
- **Rígida**: sin movimiento (soldada, atornillada).
- **Rotacional**: gira alrededor de un eje (eje en rodamiento, bisagra).
- **Corredera**: se desliza en una dirección (guía lineal).
- **Cilíndrica**: gira y desliza a lo largo del mismo eje (pistón en cilindro).
- **Plana**: se mueve sobre un plano (pieza sobre mesa).
- **Esférica**: gira en todas direcciones (rótula).
- **Parámetros comunes**: en todas las uniones.
  - ↳ **Origen 1 / Origen 2**: punto y ejes de cada pieza que se harán coincidir (centro de un círculo, punto medio de arista, centro de cara).
  - ↳ **Alinear**: invierte la orientación.
  - ↳ **Desfase / Espacio entre caras**: separación entre orígenes.
  - ↳ **Pestaña Límites**: ángulo o distancia mínima y máxima (por ejemplo una puerta que solo abre 110°).
  - ↳ **Animar**: vista previa del movimiento.
  - ↳ **Bloquear / Proteger**: clic derecho en la unión; bloquea el grado de libertad temporalmente.

Una unión posiciona y define el movimiento en un solo paso usando **orígenes** (centros de aristas circulares, puntos medios, vértices).

1. **Ensamblar › Unión**. Tipo: **Automático**, Rígido, **Rotacional**, Corredera, Cilíndrico, Plano, Bola.
2. Origen 1: pasa el ratón por la arista circular del hombro del eje y haz clic en el punto central. Origen 2: arista superior del agujero de la base.
3. Botones *Invertir componente* y *Alinear* para corregir orientación; separación y límites (pestaña Límites: ángulo inicial, mínimo, máximo).
4. Aceptar. Arrastra el eje: solo puede girar.

![Unión](../img/06_06_dialogo_union.jpg)

*Diálogo Unión: tipo, conectar (dos orígenes), alinear y separación.*

<a id="a-restricciones"></a>

## Restricciones: estándar, movimiento, transicional y conducir `probado`

#### 🌳 Restringir (Constrain, C): cada tipo

- **Pestaña Ensamblaje**: relaciones de posición.
  - ↳ **Coincidencia (Mate)**: caras enfrentadas, ejes coincidentes, punto con punto.
    - ↳ *Solución*: Coincidencia (caras opuestas) o Al ras (Flush, caras en el mismo sentido).
    - ↳ *Desfase*: distancia entre las caras.
  - ↳ **Ángulo**: ángulo entre caras o aristas: dirigido, no dirigido o con referencia explícita.
  - ↳ **Tangente**: cilindro o esfera tocando una cara o cilindro (interior o exterior).
  - ↳ **Inserción (Insert)**: tornillo en agujero en un paso: ejes coincidentes y caras al ras.
  - ↳ **Simetría**: dos componentes simétricos respecto a un plano.
- **Pestaña Movimiento**: relaciones de transmisión.
  - ↳ **Rotación**: dos piezas giran con una relación (engranajes): relación o número de dientes, sentido directo o inverso.
  - ↳ **Rotación-traslación**: piñón y cremallera: distancia por vuelta.
- **Pestaña Transicional**: una cara sigue a otra mientras se mueve (leva y seguidor).
- **Pestaña Conjunto de restricciones**: alinear sistemas de coordenadas de usuario (UCS) de dos piezas.
- **Conducir (Drive)**: clic derecho en una restricción de ángulo o distancia > Conducir: anima de un valor a otro, con pasos, y detecta colisiones durante el movimiento.
- **Grados de libertad**: Vista > Grados de libertad muestra las flechas de lo que aún puede moverse.

1. **Ensamblar › Restringir** (tecla **C**). Pestaña **Ensamblar**: **Coincidencia** (caras enfrentadas o ejes alineados), **Nivelación** (flush, caras mirando igual), **Ángulo**, **Tangente**, **Insertar** (eje + cara a la vez, ideal para tornillos) y **Simetría**.
2. En el modelo: tapa y guarda con dos Nivelaciones (planos YZ y XZ con la base) y una Nivelación con desfase en XY (90 mm y −60 mm).
3. Pestaña **Movimiento**: relación de **rotación** (engranajes, relación 57/23) o **rotación-traslación** (piñón-cremallera: distancia por revolución).
4. Pestaña **Transicional**: una cara sigue a otra (seguidor de leva).
5. **Conjunto de restricciones**: alinea sistemas de coordenadas de usuario (SCU).
6. **Conducir**: clic derecho en una restricción de ángulo o desfase › **Conducir**: define inicio, fin, pasos, repeticiones; marca *Detección de colisión* para que se detenga en el primer choque y graba AVI.
7. Usa **Contactos** (Inspeccionar › Activar resolución de contacto) para movimientos con choques reales.

![Restringir](../img/06_07_dialogo_restringir.jpg)

*Diálogo Restringir con sus cuatro pestañas.*

<a id="a-conflictos"></a>

## Diagnóstico de restricciones en conflicto `probado`

En el proyecto se usaron, a propósito, dos *Coincidencias* entre planos XY junto a *Nivelaciones* en los otros planos: la coincidencia exige normales opuestas y la nivelación normales iguales, imposible a la vez. Inventor lo avisa al abrir comandos:

![Aviso de conflicto](../img/06_13_aviso_restricciones_conflictivas.jpg)

*Aviso de restricciones conflictivas. Pulsa **Mensajes** para ver cuáles.*

1. En el navegador, las restricciones con problemas muestran un icono rojo o amarillo. Clic derecho › **Reconocer** o **Diagnosticar** abre el Diseñador de relaciones.
2. Suprime la sospechosa y vuelve a actualizar. Cambia Coincidencia por Nivelación (o al revés) o elimina la redundante.
3. Vista **Relaciones** del navegador (Modelado › Relaciones) para ver todo lo que restringe a un componente.

<a id="a-topdown"></a>

## Diseño Top-Down con pieza maestra y piezas adaptativas

1. **Esqueleto primero**: crea la pieza maestra con layout y parámetros ([ver 1.10](02_piezas.md#m-derivar)); colócala fija en el origen del ensamble.
2. **Crear componente en contexto**: **Ensamblar › Crear**, nombre y plantilla, elige una cara o plano del esqueleto como plano de boceto. Proyecta la geometría del esqueleto (queda vinculada).
3. **Alternativa robusta**: deriva el esqueleto en cada pieza (**Crear componentes** o Derivar); evita referencias cruzadas entre piezas hermanas.
4. **Piezas adaptativas**: clic derecho en un componente › **Adaptable**. Sus bocetos o extrusiones sin cotas se ajustan a las restricciones del ensamble (por ejemplo, una arandela que toma el diámetro del tornillo). Úsalas con moderación: ralentizan y son difíciles de depurar.
5. Desactiva el vínculo (**clic derecho › Romper/Suprimir vínculo**) cuando el diseño se congele.

<a id="a-estados"></a>

## Estados de modelo y vistas de diseño `probado`

#### 🌳 Vistas de diseño y otras representaciones

- **Vista de diseño (Design View)**: guarda visibilidad, colores y cámara sin cambiar el modelo. Ejemplo: "Explosion_Visual", "Sin tapa".
  - ↳ **Bloquear**: impide que se cambie al trabajar.
  - ↳ **Asociativa**: en planos, la vista sigue los cambios de la vista de diseño.
- **Posicional (Positional)**: guarda posiciones de movimiento (cilindro recogido / extendido) cambiando valores de restricciones.
- **Estado de modelo**: suprime componentes, cambia BOM o iProperties por variante (Sin_Guarda).
- **Estado de sustitución**: reemplaza el ensamble por una pieza simplificada para usarla en ensambles mayores.

1. Estados del modelo (ensamble): nuevo estado `Sin_Guarda` › activarlo › clic derecho en la guarda › **Suprimir**. También pueden sustituir componentes o cambiar iProperties; reemplaza a los antiguos niveles de detalle.
2. **Representaciones › Vista**: guardan visibilidad, colores, cámara y secciones, sin cambiar la BOM. Nueva vista `Explosion_Visual`.
3. **Posicional**: guarda posiciones alternativas (ángulo de una unión, desfase de una restricción) para mostrar el mecanismo abierto y cerrado en el plano.

![Estado sin guarda](../img/06_04_estado_sin_guarda.jpg)

*Estado de modelo sin guarda.*

![Navegador ensamble](../img/06_05_navegador_ensamble.jpg)

*Navegador: Estados del modelo, Relaciones, Representaciones.*

<a id="a-grandes"></a>

## Interferencias y gestión de grandes ensambles `probado`

#### 🌳 Inspeccionar y rendimiento en ensambles

- **Análisis de interferencias**: elige conjuntos de componentes; muestra los volúmenes que se atraviesan en rojo y su volumen.
- **Detección de contacto**: con Conducir o arrastre, detiene el movimiento al chocar (activa "Contact Solver" en los componentes).
- **Modo Express**: abre solo gráficos; los comandos se activan al cargar completo.
- **Simplificar (Simplify)**: crea una pieza ligera del ensamble quitando detalles internos (para enviar a clientes o usar en layouts).
- **Nivel de detalle de gráficos**: menos facetas al girar.
- **Abrir con estado de sustitución**: no carga las piezas originales.
- **Suprimir componentes**: libera memoria (no los carga); Visibilidad solo los oculta.
- **Opciones de ensamble**: actualización diferida, carga rápida, abrir componentes en modo de solo lectura.

1. **Inspeccionar › Analizar interferencia**: Grupo 1 y Grupo 2 (o todo contra todo). El informe lista volumen y centroide de cada choque. En el modelo: **0 interferencias**.
2. **Modo Express**: **Herramientas › Opciones de aplicación › Ensamblaje › Activar modo Express** y umbral de apertura. Abre solo gráficos; se pasa a modo completo con un clic cuando necesitas editar.
3. **Actualización diferida** en la misma pestaña: no recalcula hasta que pulsas Actualizar.
4. **Simplificar** (**Ensamblar › Simplificar**): crea una pieza ligera con envolventes, quitando agujeros, piezas internas y detalles por tamaño. **Shrinkwrap** (Crear sustituto derivado) genera una pieza única para usar como sustituto en un estado de modelo.
5. Usa estados de modelo con sustitutos para ensambles de cientos de piezas y vistas de diseño para ocultar lo que no estás editando.

![Interferencias](../img/06_08_dialogo_interferencias.jpg)

*Analizar interferencia.*

![Inspeccionar ensamble](../img/06_11_pestana_inspeccionar_ensamble.jpg)

*Inspeccionar en ensamble: medir, interferencia, contactos, análisis de huecos.*

<a id="a-bom"></a>

## Lista de materiales (BOM) `probado`

#### 🌳 Lista de materiales (BOM)

- **Vista Modelo**: árbol completo del ensamble (todo, sin agrupar).
- **Vista Solo piezas**: todas las piezas en lista plana con cantidades totales (para compras y fabricación).
- **Vista Estructurada**: por niveles (primer nivel o todos), con subensambles.
- **Estructura de cada componente**: cómo cuenta en la lista.
  - ↳ **Normal**: se fabrica o compra, aparece.
  - ↳ **Comprado**: aparece como un solo elemento aunque sea un subensamble (un motor).
  - ↳ **Fantasma**: el subensamble no aparece, pero sus piezas sí (agrupación solo para modelar).
  - ↳ **Referencia**: no aparece ni cuenta masa (contexto, piezas de terceros).
  - ↳ **Inseparable**: subensamble soldado que se trata como unidad.
- **Cantidad base y unidades**: piezas por unidad, metros (perfiles, cables), kg.
- **Combinar filas con mismo número de pieza**: agrupa idénticos.
- **Exportar lista de materiales**: a Excel, CSV o Access.
- **Ordenar y renumerar**: números de elemento que usarán los globos del plano.

1. **Ensamblar › Lista de materiales**.
2. Pestaña **Modelo**: datos de cada archivo. Activa las vistas **Estructurado** (con subensambles, niveles) y **Solo piezas** (todo plano, para compras) con clic derecho en la pestaña.
3. **Estructura de BOM** por componente: Normal, **Fantasma** (subensamble que no aparece, se ven sus hijos), **Referencia** (no cuenta), **Comprado**, **Inseparable** (soldadura).
4. **Ítems virtuales**: crea un componente virtual (**Ensamblar › Crear** › *Componente virtual*) para pintura, grasa o etiquetas: está en la BOM pero no tiene geometría.
5. Unidades de cantidad (por ejemplo metros de tubo usando un parámetro de longitud), combinación de filas y exportación a Excel.

![Lista de materiales](../img/11_06_editor_bom.jpg)

*Editor de lista de materiales del reductor.*

<a id="a-presentacion"></a>

## Presentaciones (.ipn): despieces y animaciones de montaje

#### 🌳 Entorno de presentación

- **Insertar modelo**: elige el ensamble y la vista de diseño.
- **Ajustar componentes (Tweak Components)**: mueve o gira componentes; cada ajuste queda como paso de la línea de tiempo.
  - ↳ **Movimiento**: traslación en X, Y, Z o rotación.
  - ↳ **Trazo (Trail)**: línea que indica el recorrido del componente en el plano.
  - ↳ **Duración**: tiempo del paso en la animación.
- **Panel de guion gráfico (Storyboard)**: línea de tiempo con todos los pasos; arrastra para reordenar o solapar.
- **Instantánea (Snapshot)**: vistas fijas que puedes usar en planos o como imagen.
- **Cámara**: captura posiciones de cámara para recorridos.
- **Opacidad**: desvanece componentes durante la animación.
- **Publicar vídeo / imagen**: AVI o WMV y PNG de alta resolución para manuales de montaje.

Archivo > Nuevo > Presentación. Inserta el ensamble y crea "historias" de desplazamientos que puedes reproducir, exportar a vídeo o usar como vista explosionada en el plano.

---

[← 2. Chapa, estructuras, tuberías y Design Accelerator](03_especiales.md) · [🏠 Índice](../README.md) · [4. Automatización y estandarización →](05_automatizacion.md)
