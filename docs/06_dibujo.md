[← 4. Automatización y estandarización](05_automatizacion.md) · [🏠 Índice](../README.md) · [6. Gestión de datos y colaboración →](07_datos.md)

<a id="dibujo"></a>

# 5. Documentación técnica 2D y manufactura

**En este módulo:** [Normas de dibujo ISO / ASME `probado`](#d-normas) · [Vistas base, proyectadas, sección, detalle y rotura `probado`](#d-vistas) · [Acotado funcional `probado`](#d-cotas) · [Ajustes y tolerancias dimensionales (ISO 286)](#d-iso286) · [Tolerancias geométricas (GD&T) y datums](#d-gdt) · [Lista de piezas y globos `probado`](#d-lista)

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> El **plano** es lo que se entrega al taller. En Inventor no se dibuja a mano: se colocan **vistas** que se proyectan del modelo 3D y se actualizan solas. Aprenderás a elegir norma (ISO o ASME), a colocar vistas base, proyectadas, auxiliares, de **sección**, de **detalle** y con rotura, a **acotar** recuperando cotas del modelo o añadiéndolas, a poner **tolerancias** y ajustes ISO 286 (H7/g6), **tolerancias geométricas** GD&T, notas de agujero, símbolos de soldadura y de acabado superficial, y a sacar la **lista de piezas** con **globos**. También a configurar el **cajetín** y los estilos para que todos tus planos salgan iguales.
>
> Al terminar podrás hacer el plano de fabricación de cualquier pieza y el plano de montaje de cualquier ensamble, listos para imprimir en PDF.

![Plano de la base](../img/08_01_plano_base_vistas.jpg)

*Plano MR-001: vista frontal acotada, lateral, isométrica sombreada, sección A-A y detalle B.*

<a id="d-normas"></a>

## Normas de dibujo ISO / ASME `probado`

#### 🌳 Editor de estilos (Administrar > Editor de estilos)

- **Norma (Standard)**: ISO, ASME, DIN, JIS, GB, BSI; define el estilo por defecto de todo.
  - ↳ **General**: unidades, decimal coma o punto, primer o tercer diedro.
  - ↳ **Estilos de vista**: etiquetas y escala por defecto.
  - ↳ **Estilos de objeto por defecto**: qué estilo de cota, texto, capa usa cada objeto.
- **Estilos de cota**: unidades, precisión, tolerancias, texto, flechas.
- **Estilos de texto**: fuente, altura, ancho.
- **Capas**: líneas visibles, ocultas, de centro, de sección: color, grosor, tipo.
- **Rayado (Hatch)**: patrón, ángulo y escala por material.
- **Estilo de lista de piezas**: columnas, orden, títulos.
- **Globos**: forma (círculo, hexágono), texto.
- **Símbolos de soldadura y GD&T**: normas visuales.
- **Guardar en biblioteca**: comparte el estilo con todos los archivos del proyecto.
- **Limpiar estilos**: borra estilos no usados.

1. **Administrar › Editor de estilos › Norma**: elige **Norma por defecto (ISO)** o (ANSI-mm) y haz clic derecho › Activar. Define proyección (**primer diedro** para ISO, tercero para ASME), unidades, estilos de cota, texto, centros, rayado y lista de piezas.
2. Estilo de cota: unidades mm, precisión, separador decimal coma, tolerancia por defecto, ceros finales.
3. Borde y cajetín: **Recursos para dibujos › Bordes/Cuadros de rotulación** en el navegador (clic derecho › Insertar). Edita el cajetín para que lea iProperties.
4. Guarda todo en tu plantilla .idw/.dwg ([ver 0](01_preparacion.md#p-plantillas)).

<a id="d-vistas"></a>

## Vistas base, proyectadas, sección, detalle y rotura `probado`

#### 🌳 Pestaña Colocar vistas

- **Base (Base View)**: primera vista del modelo.
  - ↳ **Archivo**: pieza o ensamble; estado de modelo, vista de diseño y posicional.
  - ↳ **Orientación**: frontal, superior, isométrica... o personalizada con el ViewCube.
  - ↳ **Escala**: 1:1, 1:2, 2:1... Desde la base, las proyectadas la heredan.
  - ↳ **Estilo**: con líneas ocultas, sin ocultas, sombreada.
  - ↳ **Etiqueta de vista**: nombre y escala visibles.
  - ↳ **Pestaña Opciones de visualización**: roscas, tangentes, marcas de centro, soldaduras, piezas de referencia.
  - ↳ **Pestaña Recuperar cotas**: trae las cotas del modelo al colocar la vista.
- **Proyectada (Projected)**: arrastra desde la base hacia arriba, abajo, los lados o en diagonal (isométrica). Primer diedro (ISO, Europa) o tercer diedro (ASME).
- **Auxiliar**: vista perpendicular a una arista inclinada (ver una cara en verdadera magnitud).
- **Sección (Section)**: dibujas la línea de corte y arrastras la vista.
  - ↳ **Profundidad**: completa o una distancia.
  - ↳ **Método**: proyección o alineada (cortes quebrados que se desarrollan).
  - ↳ **Incluir cortes de cara / rayado**: patrón de rayado por material (estilo de rayado).
  - ↳ **Componentes que no se seccionan**: ejes, tornillos y pasadores (clic derecho en el navegador > Participación en la sección).
- **Detalle (Detail)**: círculo o rectángulo ampliado a otra escala; contorno suave o dentado.
- **Superposición (Overlay)**: muestra dos posiciones de un mecanismo en la misma vista.
- **Borrador (Draft)**: vista vacía para dibujar 2D a mano.
- **Modificar vistas**: actúan sobre vistas existentes.
  - ↳ **Rotura (Break)**: acorta piezas largas quitando la parte central (ejes, perfiles).
  - ↳ **Corte parcial (Break Out)**: quita material dentro de un contorno de boceto para ver el interior.
  - ↳ **Recorte (Crop)**: muestra solo una zona de la vista.
  - ↳ **Cortar (Slice)**: sección de grosor cero.
  - ↳ **Alinear y girar vista**: alineación horizontal/vertical o ángulo.
- **Hojas**: nueva hoja, formato de hoja (A4, A3...), borde y cajetín desde la biblioteca de recursos de dibujo.

1. **Insertar vistas › Base**: archivo, estado de modelo, vista de diseño, orientación (ViewCube), estilo (líneas ocultas, sin ocultas, sombreado), escala (1:2) y etiqueta. Al colocarla, arrastra hacia los lados para crear **proyectadas** en el mismo comando.
2. **Sección**: selecciona la vista padre, dibuja la línea de corte (puede ser quebrada), clic derecho › Continuar, coloca la vista. Opciones: profundidad, escala, rayado, corte **alineado** o desplazado.
3. **Detalle**: vista padre, centro y radio (circular o rectangular), escala (1,5:1), estilo de borde (con o sin línea de conexión).
4. **Rotura**: acorta piezas largas (el eje) con dos líneas de rotura; estilo rectangular o estructural.
5. **Corte parcial** (Break Out): necesita un boceto cerrado asociado a la vista; profundidad desde punto o hasta agujero.
6. **Recortar**, **Corte** (slice) y **Superpuesta** (posiciones) completan las vistas.

![Insertar vistas](../img/08_02_pestana_colocar_vistas.jpg)

*Pestaña Insertar vistas.*

![Vista base](../img/08_03_dialogo_vista_base.jpg)

*Diálogo Vista de dibujo (vista base).*

<a id="d-cotas"></a>

## Acotado funcional `probado`

#### 🌳 Pestaña Anotar: cotas, notas y símbolos

- **Cota (Dimension)**: igual que en boceto: longitud, distancia, ángulo, radio, diámetro.
  - ↳ **Precisión y tolerancia**: al editar: decimales, tipo (simétrica, desviación, límites, ajuste ISO).
  - ↳ **Texto**: prefijos como 4x, Ø o (REF).
- **Línea base (Baseline)**: varias cotas desde una misma referencia.
- **Ordenada (Ordinate)**: cotas desde un cero, sin líneas de cota (piezas de CNC).
- **Cadena (Chain)**: cotas consecutivas.
- **Recuperar cotas del modelo**: trae las cotas del 3D a la vista elegida.
- **Organizar**: alinea y separa las cotas automáticamente.
- **Agujero y rosca (Hole/Thread Notes)**: nota automática (4x Ø11 pasante, M10x1,5 - 6H).
- **Chaflán**: nota de chaflán (8 x 45°).
- **Marcas y líneas de centro**: marcas de centro, línea de centro, bisectriz, patrón de centros.
- **Símbolos**: notación normalizada.
  - ↳ **Acabado superficial**: rugosidad Ra y proceso.
  - ↳ **Soldadura**: tipo de cordón, garganta, longitud, todo alrededor, en campo.
  - ↳ **Control de operación (GD&T)**: marco de tolerancia geométrica.
  - ↳ **Identificador de referencia (Datum)**: letra A, B, C sobre una cara.
  - ↳ **Objetivo de referencia**: puntos o zonas de referencia.
- **Texto y directriz**: notas libres; pueden incluir iProperties y parámetros que se actualizan.
- **Tablas**: información tabulada.
  - ↳ **Lista de piezas**: desde la BOM del ensamble.
  - ↳ **Globos**: números de elemento (uno a uno o Automático).
  - ↳ **Tabla de agujeros**: coordenadas de todos los agujeros desde un origen.
  - ↳ **Tabla de revisiones**: historial de cambios con nube de revisión.
  - ↳ **Tabla general**: de un Excel o vacía.
  - ↳ **Tabla de plegado (chapa)**: lista de pliegues.
- **Lista de cortes de soldadura y estructuras**: longitudes de perfiles.

1. **Anotar › Recuperar anotaciones de modelo**: trae las cotas del boceto (13 en la vista frontal). Elimina las que no son funcionales.
2. **Cota** (tecla D): lineal, alineada, angular, diámetro, radio. **Línea base**, **Cadena** y **Coordenadas** para series.
3. **Agujero y rosca**: nota automática con diámetro, profundidad y rosca (`4x Ø11 pasante`).
4. Acota según función: distancia entre agujeros de montaje desde un datum, no desde el chaflán; diámetros de ajuste con tolerancia.
5. **Organizar** alinea y separa cotas automáticamente.

![Pestaña Anotar](../img/08_04_pestana_anotar.jpg)

*Pestaña Anotar: cotas, notas de agujero, símbolos (superficie, soldadura, GD&T), texto, tablas, listas y globos.*

<a id="d-iso286"></a>

## Ajustes y tolerancias dimensionales (ISO 286)

#### 🌳 Ajustes ISO 286 para novatos

- **Tolerancia**: cuánto puede variar una medida respecto a la nominal (Ø35 +0,025/0).
- **Letra**: posición de la zona de tolerancia. Mayúscula = agujero, minúscula = eje.
  - ↳ **H (agujero)**: empieza justo en la medida nominal hacia arriba; es la base del sistema agujero-base, el más usado.
  - ↳ **h (eje)**: termina justo en la nominal hacia abajo.
  - ↳ **Letras antes de H/h (a…g)**: ejes más pequeños: dejan holgura.
  - ↳ **Letras después (k…z)**: ejes más grandes: dan apriete.
- **Número (grado IT)**: tamaño de la tolerancia: 6 y 7 en mecanizado de precisión, 9 a 11 en piezas normales.
- **Ajustes típicos**: combinación agujero/eje.
  - ↳ **H7/g6**: deslizante con poco juego (piezas que se mueven guiadas).
  - ↳ **H7/h6**: deslizante justo (centrado, se monta a mano).
  - ↳ **H7/k6**: de transición (rodamientos en ejes, montaje con mazo).
  - ↳ **H7/p6**: con apriete (montaje a prensa, transmite par sin chaveta).
- **En Inventor**: al editar una cota > Precisión y tolerancia > Ajuste: elige agujero y eje; muestra los valores o solo las letras.

1. Doble clic en la cota del alojamiento Ø35 › pestaña **Precisión y tolerancia**.
2. Método: **Límites/ajustes - Mostrar tamaño de tolerancia** (o *apilado*, *lineal*), agujero **H7**; en la cota del eje, eje **k6**.
3. Inventor calcula las desviaciones: Ø35 H7 = +0,025/0 y Ø35 k6 = +0,018/+0,002 (ajuste de transición para rodamiento).
4. También puedes definir la tolerancia en el modelo (fx › columna Tolerancia, o al editar la cota del boceto) y recuperarla en el plano.
5. Para tolerancias generales usa una nota: *Tolerancias generales ISO 2768-mK*.

| Uso | Agujero | Eje | Tipo |
|---|---|---|---|
| Juego holgado (giratorio libre) | H11 | c11 | Juego |
| Deslizante preciso | H7 | g6 | Juego |
| Localizado, montaje a mano | H7 | h6 | Juego/transición |
| Rodamientos, poleas con chaveta | H7 | k6 | Transición |
| Bujes a presión | H7 | p6 | Apriete |

<a id="d-gdt"></a>

## Tolerancias geométricas (GD&T) y datums

#### 🌳 Símbolos de tolerancia geométrica (GD&T)

- **Forma**: la cara respecto a sí misma, sin referencia.
  - ↳ **Planitud ⏥**: la cara cabe entre dos planos separados el valor de tolerancia.
  - ↳ **Rectitud ⏤**: de una línea o eje.
  - ↳ **Redondez ○**: de una sección circular.
  - ↳ **Cilindricidad ⌭**: de todo un cilindro.
- **Orientación**: respecto a una referencia (datum).
  - ↳ **Perpendicularidad ⟂**: cara o eje a 90° de la referencia.
  - ↳ **Paralelismo ∥**: paralela a la referencia.
  - ↳ **Inclinación ∠**: a un ángulo dado.
- **Posición**: dónde está.
  - ↳ **Posición ⌖**: centro de un agujero dentro de una zona cilíndrica; lo más usado en patrones de agujeros.
  - ↳ **Concentricidad / Simetría**: centros que coinciden.
- **Perfil**: forma de una línea o de una superficie respecto a su forma teórica.
- **Alabeo (Runout) ↗**: oscilación al girar la pieza sobre su eje (simple o total); típico de ejes.
- **Marco de control**: símbolo | tolerancia (con Ø si la zona es cilíndrica y modificadores Ⓜ, Ⓛ) | referencias A, B, C.
- **Referencias (datums)**: caras que definen el sistema de medición; A apoya primero, luego B, luego C.

1. **Anotar › Símbolos › Identificador de referencia** (datum): clic en la arista o línea de cota, arrastra y coloca; letra A para la cara de apoyo (trasera de la placa), B para el agujero del eje.
2. **Anotar › Símbolos › Marco de control de operación**: clic en la geometría (o en la línea de cota para controlar un tamaño), luego en el diálogo elige símbolo, tolerancia, modificador (Ⓜ máximo material, Ⓛ mínimo) y datums.
3. Ejemplos para la base: planitud 0,05 en A; **perpendicularidad** Ø0,02 del agujero del eje respecto a A; **posición** Ø0,2 Ⓜ de los 4 agujeros respecto a A y B.
4. En 3D: **Anotar (pieza) › Tolerancia** con el asesor de tolerancias (MBD), que avisa de esquemas incompletos. Esas anotaciones se recuperan en el plano.

<a id="d-lista"></a>

## Lista de piezas y globos `probado`

1. Hoja 2 con vista isométrica del ensamble.
2. **Anotar › Lista de piezas**: selecciona la vista, elige vista de BOM (**Estructurado** o **Solo piezas**) y nivel (primer nivel o todos), colócala arriba a la derecha.
3. Doble clic en la tabla: columnas (añade iProperties como Material o Masa), ordenar, agrupar, ocultar filas, dividir tabla.
4. **Globos** uno a uno (clic en la arista del componente, arrastra) o **Globo automático**: vista, componentes, ubicación alrededor, orden.
5. La numeración sale de la BOM del ensamble: renumera allí para que todos los planos coincidan.

![Lista de piezas y globos](../img/08_07_plano_ensamble_lista_globos.jpg)

*Hoja 2: isométrica sombreada, lista de piezas (4 filas) y 4 globos.*

![Globos automáticos](../img/08_08_dialogo_globos_auto.jpg)

*Referencia numérica automática (globos).*

![Lista de piezas](../img/08_09_dialogo_lista_piezas.jpg)

*Diálogo Lista de piezas.*

---

[← 4. Automatización y estandarización](05_automatizacion.md) · [🏠 Índice](../README.md) · [6. Gestión de datos y colaboración →](07_datos.md)
