[← Ruta de aprendizaje: de novato a maestro](00_ruta.md) · [🏠 Índice](../README.md) · [1. Modelado de piezas de nivel avanzado →](02_piezas.md)

<a id="preparacion"></a>

# 0. Preparación: antes de dibujar la primera línea

**En este módulo:** [La ventana de Inventor, zona por zona](#p-interfaz) · [Proyecto modelo y lista de archivos](#p-proyecto) · [Archivo de proyecto (.ipj)](#p-ipj) · [Opciones de aplicación, opciones del documento y unidades](#p-opciones) · [Plantillas y estilos corporativos (.ipt, .iam, .idw/.dwg)](#p-plantillas)

Tres decisiones evitan el 80% de los problemas posteriores: dónde viven los archivos (proyecto), en qué unidades y norma trabajas (plantillas) y cómo nombras las cosas.

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> Antes de modelar hay que saber **moverse por la pantalla** y dejar el programa bien configurado. En este módulo aprendes qué es cada zona de la ventana, cómo girar, desplazar y ampliar la vista con el ratón, qué tipos de archivo usa Inventor y para qué sirve cada uno, cómo crear un **proyecto** (la carpeta donde Inventor busca tus archivos), cómo poner las unidades en milímetros y la norma ISO, y cómo guardar todo eso en **plantillas** para no repetirlo nunca más.
>
> Si nunca abriste Inventor, lee este módulo completo con el programa delante. Si ya lo usas, revisa sobre todo plantillas y proyectos: ahí nacen la mayoría de los vínculos rotos y de los planos en pulgadas.

<a id="p-interfaz"></a>

## La ventana de Inventor, zona por zona

#### 🌳 Zonas de la pantalla

- **Pantalla Inicio (Home)**: aparece al abrir Inventor o al cerrar todos los archivos. Desde aquí empiezas cualquier trabajo.
  - ↳ **Nuevo**: crea un archivo eligiendo una plantilla: Pieza, Ensamble, Dibujo o Presentación.
  - ↳ **Abrir**: abre un archivo existente del disco o del proyecto.
  - ↳ **Proyectos**: muestra y cambia el proyecto activo (la carpeta de trabajo, ver más abajo).
  - ↳ **Recientes**: miniaturas de los últimos archivos; con la chincheta los dejas fijos.
- **Barra de acceso rápido (Quick Access)**: fila de iconos pequeños arriba a la izquierda, siempre visible.
  - ↳ **Nuevo, Abrir, Guardar**: atajos de archivo. Guardar es Ctrl+S.
  - ↳ **Deshacer / Rehacer**: Ctrl+Z / Ctrl+Y. El número de pasos se fija en Opciones de la aplicación.
  - ↳ **Material**: lista desplegable para asignar el material de la pieza (cambia la masa).
  - ↳ **Aspecto**: color o textura visual. No cambia la masa.
  - ↳ **Parámetros (fx)**: abre la tabla de parámetros del archivo.
  - ↳ **Actualizar**: recalcula el modelo tras un cambio (el rayo se pone amarillo cuando hace falta).
- **Cinta de opciones (Ribbon)**: la franja grande de botones arriba. Cambia según lo que estés haciendo.
  - ↳ **Pestañas**: cada pestaña agrupa un tipo de trabajo.
    - ↳ *Modelo 3D*: crear y modificar sólidos (extrusión, revolución, agujero, empalme...).
    - ↳ *Boceto*: aparece al editar un boceto: líneas, círculos, cotas, restricciones.
    - ↳ *Inspeccionar*: medir, analizar curvatura, cebra, ángulo de salida, interferencias.
    - ↳ *Herramientas*: opciones de la aplicación, del documento, materiales, complementos.
    - ↳ *Administrar*: parámetros, estilos, iLogic, derivar, crear componentes, insertar objetos.
    - ↳ *Vista*: estilo visual (sombreado, alámbrico), sombras, ventanas, visibilidad de objetos.
    - ↳ *Entornos*: entra en módulos especiales: análisis de tensión, simulación dinámica, estructuras, impresión 3D.
    - ↳ *Primeros pasos*: tutoriales y novedades de la versión.
  - ↳ **Paneles**: grupos de botones dentro de cada pestaña (Crear, Modificar, Patrón, Trabajo...).
    - ↳ *Flecha del panel*: despliega comandos ocultos del panel.
    - ↳ *Botón con flecha*: un comando con variantes (por ejemplo Patrón > Rectangular / Circular).
- **Navegador (Browser)**: el árbol a la izquierda. Es la historia del modelo: cada operación en el orden en que se creó.
  - ↳ **Estados del modelo**: variantes de la misma pieza (ver módulo 1).
  - ↳ **Vista**: vistas guardadas de cámara y visibilidad.
  - ↳ **Origen**: planos XY, XZ, YZ, ejes X, Y, Z y punto central. Base de todo el modelo.
  - ↳ **Operaciones**: cada extrusión, agujero, etc. Doble clic para editarla; clic derecho para más opciones.
  - ↳ **Marca de fin de pieza (End of Part)**: arrástrala hacia arriba para "retroceder en el tiempo" y añadir algo antes.
  - ↳ **Buscar**: la lupa arriba del navegador filtra por nombre en modelos grandes.
- **Área gráfica**: donde ves y seleccionas el modelo. Clic selecciona, Ctrl+clic suma o quita de la selección, arrastrar de izquierda a derecha selecciona lo que queda dentro.
- **ViewCube**: el cubo arriba a la derecha.
  - ↳ **Clic en una cara**: vista frontal, superior, etc.
  - ↳ **Clic en arista o esquina**: vistas inclinadas e isométrica.
  - ↳ **Casa**: vuelve a la vista inicial (F6).
  - ↳ **Clic derecho**: fijar la vista actual como frontal o como inicial.
- **Barra de navegación**: la columna de iconos al lado derecho.
  - ↳ **Desplazar (Pan)**: mueve la vista (F2).
  - ↳ **Zoom**: amplía (F3); Zoom todo ajusta el modelo a la pantalla.
  - ↳ **Órbita libre**: gira la vista (F4).
  - ↳ **Mirar a (Look At)**: pone la cara o boceto seleccionado de frente a ti. Muy usado al bocetar.
- **Barra de estado**: abajo. Muestra instrucciones del comando activo ("Seleccione una cara") y en bocetos cuántas cotas faltan.
- **Menú marcador (Marking Menu)**: clic derecho en el área gráfica: un círculo de comandos frecuentes alrededor del cursor y una lista debajo. Aceptar, Cancelar y Repetir último comando están ahí.
- **Mini barra y manipuladores**: al usar un comando aparecen flechas para arrastrar y un cuadrito con el valor: puedes escribir la medida sin ir al panel.

#### 🌳 Ratón y teclas para moverte

- **Rueda del ratón**: girarla amplía o reduce (zoom) hacia el cursor.
- **Pulsar la rueda y arrastrar**: desplaza la vista (pan).
- **Mayús + rueda pulsada y arrastrar**: orbita (gira la vista). También F4 o el icono de órbita.
- **F5**: vuelve a la vista anterior.
- **F6**: vista isométrica inicial (casa del ViewCube).
- **F7**: corta los gráficos (Slice Graphics) en un boceto para ver dentro de la pieza.
- **Fin (End)**: ajusta el zoom a la selección actual.
- **Esc**: cancela el comando activo. Si algo "se queda pegado", pulsa Esc dos veces.
- **Intro / Enter**: acepta. Barra espaciadora: repite el último comando en muchos casos.
- **Atajos de comandos**: tecla de una letra en el área gráfica: S boceto 2D, D cota, E extrusión, R revolución, H agujero, L línea, P colocar (ensamble), C restringir (ensamble), J unión (ensamble). Se cambian en Herramientas > Personalizar > Teclado.

#### 🌳 Tipos de archivo

- **.ipt (pieza)**: un solo componente: la base, el eje, una chapa. Puede tener varios cuerpos sólidos dentro.
- **.iam (ensamble)**: une piezas y subensambles con uniones o restricciones. No contiene geometría propia: apunta a los .ipt (por eso, si mueves los .ipt fuera del proyecto, el ensamble no los encuentra).
- **.idw / .dwg (dibujo)**: planos 2D sacados del 3D. Se actualizan si cambia el modelo. .dwg se puede abrir en AutoCAD.
- **.ipn (presentación)**: vistas explosionadas y animaciones de montaje para manuales.
- **.ipj (proyecto)**: archivo de texto con las rutas de búsqueda. No contiene modelos.
- **.ide (iFeature)**: operación guardada para reutilizar (un chavetero estándar, por ejemplo).
- **.stp / .igs / .sat**: formatos neutros para intercambiar con otros programas CAD.
- **.dxf**: 2D para corte láser, plasma o chorro de agua.
- **.stl / .3mf**: mallas para impresión 3D.

Al abrir Inventor ves la pantalla **Inicio**. Al crear o abrir un archivo aparece el entorno de trabajo. Estas son sus partes:

![Ventana de Inventor con una pieza nueva](../img/01_01_pieza_nueva.jpg)

*Arriba la cinta de opciones con sus pestañas; a la izquierda el navegador (árbol del modelo); en el centro el área gráfica; arriba a la derecha el ViewCube; abajo la barra de estado.*

<a id="p-proyecto"></a>

## Proyecto modelo y lista de archivos

Todo el manual se apoya en un único producto: un **soporte de reductor**. Los archivos están en `Manual_Inventor\modelo`. Ábrelos en paralelo mientras lees: verás el árbol, los nombres y los parámetros reales.

| Archivo | Qué es | Qué enseña |
|---|---|---|
| MR-000_Esqueleto.ipt | Pieza maestra multicuerpo (carcasa + tapa) | Esqueleto, multicuerpo, vaciado |
| MR-001_Base.ipt | Placa base con alojamiento | Parámetros, boceto, extrusión, agujero, patrón, empalme, chaflán, análisis de tensión, Generador de forma |
| MR-002_Eje.ipt | Eje escalonado | Revolución, chavetero, rosca, Excel, estados de modelo, iLogic |
| MR-003_Tapa.ipt | Tapa derivada del esqueleto | Derivar cuerpos y parámetros |
| MR-004_Guarda.ipt | Guarda de chapa 2 mm | Chapa, pestañas, desarrollo, DXF |
| MR-005_Transicion.ipt | Secciones para transición rectángulo-círculo | Pestaña solevada |
| MR-010_Superficies.ipt | Tolva + mango | Solevación de superficie, parche, coser, G2, barrido |
| MR-100_Reductor.iam | Ensamble principal | Uniones, restricciones, estados, BOM |
| MR-200_Bastidor.iam + esqueleto | Bastidor sobre boceto 3D | Generador de estructuras |
| MR-001_Base.idw | Plano de 2 hojas | Vistas, sección, detalle, cotas, lista de piezas, globos |
| parametros_reductor.xlsx | Tabla de parámetros | Vínculo con Excel |
| .pdf / .stp / .dxf | Salidas exportadas | Exportación |

> [!TIP]
> **Convención de nombres usada**
>
> Códigos `MR-xxx` como número de pieza, operaciones con nombre que explica su función (`Ext_Placa`, `Corte_Eje`, `Patron_Agujeros`) y parámetros cortos sin chocar con unidades. Renombrar operaciones es gratis y vale oro cuando el modelo falla seis meses después.

<a id="p-ipj"></a>

## Archivo de proyecto (.ipj)

#### 🌳 Cuadro Proyectos: qué hace cada campo

- **Lista de proyectos (arriba)**: todos los .ipj que Inventor conoce. El activo lleva un check. Doble clic para activar (con todo cerrado).
- **Nuevo**: asistente para crear un proyecto.
  - ↳ **Nuevo proyecto de usuario único**: para trabajar solo y sin servidor. El caso más común.
  - ↳ **Nuevo proyecto de Vault**: si tu empresa usa Autodesk Vault (control de versiones).
- **Examinar**: añade a la lista un .ipj que ya existe.
- **Detalles del proyecto (abajo)**: lo que contiene el proyecto activo.
  - ↳ **Tipo de proyecto**: usuario único o Vault.
  - ↳ **Ubicación**: carpeta donde vive el .ipj.
  - ↳ **Espacio de trabajo (Workspace)**: carpeta raíz donde guardas tus archivos. Todo lo que esté aquí dentro se encuentra solo.
  - ↳ **Rutas de búsqueda locales**: carpetas extra donde buscar (evítalas si puedes; mejor todo bajo el espacio de trabajo).
  - ↳ **Bibliotecas**: carpetas de solo lectura con piezas que no se modifican (normalizados, proveedores).
  - ↳ **Carpetas**: ubicaciones especiales.
    - ↳ *Plantillas*: dónde están los archivos de Archivo > Nuevo. Apúntala a una carpeta común para toda la empresa.
    - ↳ *Estilos de diseño*: biblioteca de estilos de dibujo, materiales y aspectos.
    - ↳ *Archivos del Centro de contenido*: dónde se guardan los tornillos, tuercas y perfiles que insertes.
  - ↳ **Opciones**: comportamiento.
    - ↳ *Usar nombres de archivo únicos*: Sí recomendado: Inventor avisa si dos archivos se llaman igual en carpetas distintas.
    - ↳ *Versiones antiguas para conservar*: cuántas copias guarda en la carpeta OldVersions al guardar.
    - ↳ *Nombre / Nombre abreviado*: cómo aparece en las listas.

El proyecto le dice a Inventor **dónde buscar** archivos, bibliotecas y el Centro de contenido. Si un ensamble abre con piezas "no encontradas", casi siempre es el proyecto.

1. Cierra todos los documentos (no se puede cambiar de proyecto con archivos abiertos).
2. **Archivo › Gestionar › Proyectos** (o en la pantalla Inicio, icono de proyectos).
3. **Nuevo** › *Nuevo proyecto de usuario único* (o Vault si usas Vault) › nombre y carpeta raíz (por ejemplo `Manual_Inventor\modelo`).
4. En la parte inferior revisa: **Espacio de trabajo** (carpeta raíz), **Rutas de búsqueda locales**, **Bibliotecas** (carpetas de solo lectura: normalizados, piezas de proveedor), **Carpetas** › *Plantillas*, *Estilos de diseño* y *Archivos del Centro de contenido*.
5. En **Opciones** fija *Usar nombres de archivo únicos = Sí* y el número de versiones antiguas.
6. Doble clic en el proyecto para activarlo (aparece un check).

![Diálogo Proyectos](../img/11_04_proyectos_ipj.jpg)

*Diálogo Proyectos: arriba la lista de proyectos, abajo las rutas del activo. Las carpetas de plantillas y estilos se pueden apuntar a un servidor común para toda la empresa.*

> [!TIP]
> **Regla de oro**
>
> Un proyecto por cliente o por producto, todas las rutas relativas dentro de la carpeta raíz y las bibliotecas fuera. Así puedes mover o zipear la carpeta completa sin romper vínculos.

<a id="p-opciones"></a>

## Opciones de aplicación, opciones del documento y unidades

#### 🌳 Opciones de la aplicación (Herramientas > Opciones de la aplicación)

- **General**: comportamiento global.
  - ↳ **Mostrar comandos de la cinta**: texto o solo iconos.
  - ↳ **Deshacer**: tamaño del archivo temporal de deshacer (súbelo si trabajas con ensambles grandes).
  - ↳ **Selección**: prioridad de selección y sensibilidad de la ventana de selección.
- **Archivos**: rutas por defecto.
  - ↳ **Plantillas por defecto**: unidad (mm o pulgadas) y norma de dibujo para Archivo > Nuevo.
  - ↳ **Ubicación del Centro de contenido**: carpeta local o de escritorio.
- **Colores**: tema claro u oscuro y fondo del área gráfica.
- **Visualización**: calidad de gráficos, sombreado, transparencia de componentes inactivos.
- **Hardware**: modo gráfico (Calidad, Rendimiento, Conservador). Cambia a Conservador si ves fallos de pantalla.
- **Pieza**: qué pasa al crear una pieza nueva.
  - ↳ **Boceto en pieza nueva**: crear boceto automático en el plano XY, XZ, YZ o ninguno.
- **Ensamble**: rendimiento.
  - ↳ **Modo Express**: abre ensambles grandes cargando solo los gráficos.
  - ↳ **Actualización diferida**: no recalcula hasta que pulses Actualizar.
- **Boceto**: comportamiento del boceto.
  - ↳ **Restricciones automáticas**: Inventor añade coincidencias, horizontales, etc. mientras dibujas.
  - ↳ **Ver plano de boceto (Mirar a)**: gira la cámara de frente al empezar un boceto.
  - ↳ **Proyectar aristas de objetos**: proyecta automáticamente el contorno de la cara elegida.
  - ↳ **Cotas automáticas**: pone cotas al dibujar. Útil para no olvidar ninguna.
- **Dibujo**: comportamiento en planos (recuperar cotas al colocar vistas, estilo de líneas).
- **Centro de contenido, iFeature, Notebook, Prompts**: avisos y rutas de módulos específicos.
- **Exportar / Importar**: guardar todas estas opciones a un archivo XML para copiarlas a otro PC.

#### 🌳 Configuración del documento (Herramientas > Configuración del documento)

- **Unidades**: se guardan en cada archivo.
  - ↳ **Longitud**: milímetro para trabajo en sistema internacional.
  - ↳ **Ángulo**: grados.
  - ↳ **Masa**: kilogramo.
  - ↳ **Precisión lineal / angular**: decimales mostrados (no cambia la geometría, solo cómo se ve).
  - ↳ **Visualización de cotas de modelo**: valor, nombre, expresión o tolerancia.
- **Boceto**: rejilla, separación, grosor de línea.
- **Modelado**: tolerancia 3D, iMates compactos, nombres de operación.
- **Lista de materiales**: estructura por defecto del componente.
- **Estándar**: estilos activos (iluminación, norma).
- **Por defecto de la pieza de chapa**: regla de chapa y estilo de desarrollo (solo en piezas de chapa).

**Opciones de la aplicación** (**Herramientas › Opciones › Opciones de la aplicación**) afectan a tu Inventor en cualquier archivo; **Configuración del documento** (**Herramientas › Configuración del documento**) se guarda dentro de cada archivo.

![Opciones de la aplicación](../img/11_03_opciones_aplicacion.jpg)

*Opciones de la aplicación. Pestañas clave: General (deshacer, selección), Archivos (plantilla por defecto), Pieza (boceto al crear pieza nueva), Ensamblaje (modo Express, actualización diferida), Boceto (restricciones automáticas).*

![Configuración del documento](../img/11_02_config_documento.jpg)

*Configuración del documento: pestaña **Unidades** (longitud, ángulo, masa, precisión), **Boceto**, **Modelado** (tolerancia 3D) y **Lista de materiales**.*

> [!WARNING]
> **Lo que pasó en el proyecto modelo**
>
> La plantilla métrica por defecto de esta instalación crea piezas en **centímetros** y la de dibujo en **pulgadas**. Las cotas del primer plano salieron como 3.94 en lugar de 100 mm. Solución: **Herramientas › Configuración del documento › Unidades › Longitud = milímetro** y en el plano **Administrar › Editor de estilos › Norma por defecto (ISO)**. Mejor aún: corrige tus plantillas una vez (siguiente apartado).

<a id="p-plantillas"></a>

## Plantillas y estilos corporativos (.ipt, .iam, .idw/.dwg)

1. Crea un archivo nuevo con la plantilla métrica más parecida a lo que quieres.
2. Configura unidades (mm), material por defecto, iProperties fijas (empresa, diseñador, proyecto) en **Archivo › iProperties**, parámetros de usuario habituales y, en planos, la norma, el borde, el cajetín y las capas.
3. En planos: **Administrar › Editor de estilos**; edita la norma (ISO o ASME), el estilo de cota (decimales, separador coma, tolerancias), el de texto y la lista de piezas. Luego **Administrar › Guardar estilos en biblioteca** para compartirlos.
4. Guarda como `.ipt/.iam/.idw/.dwg` dentro de la carpeta **Plantillas** del proyecto. Para que sea la plantilla por defecto, nómbrala `Standard.ipt`, `Standard.iam`, `Standard.idw` o elígela en **Archivo › Nuevo** con el botón de configuración (unidad y norma por defecto).
5. Para chapa usa una plantilla propia (`Sheet Metal.ipt`) con tus reglas de chapa ya cargadas ([ver 2.1](03_especiales.md#c-reglas)).

![Pestaña Administrar](../img/11_05_pestana_administrar.jpg)

*Pestaña Administrar: Parámetros, Editor de estilos, Actualizar/Limpiar estilos, Derivar, Crear componentes, iLogic y el Asistente de reglas.*

---

[← Ruta de aprendizaje: de novato a maestro](00_ruta.md) · [🏠 Índice](../README.md) · [1. Modelado de piezas de nivel avanzado →](02_piezas.md)
