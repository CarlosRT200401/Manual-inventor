[← 3. Ensambles complejos y rendimiento](04_ensambles.md) · [🏠 Índice](../README.md) · [5. Documentación técnica 2D y manufactura →](06_dibujo.md)

<a id="automatizacion"></a>

# 4. Automatización y estandarización

**En este módulo:** [iLogic: reglas, navegador y activadores `probado`](#i-ilogic) · [Configuradores de producto y automatización de iProperties](#i-config) · [Exportación automática de PDF, DXF y STEP `probado`](#i-export) · [Gestión y personalización del Centro de contenido](#i-cc)

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> **Automatizar** es enseñarle a Inventor a tomar decisiones de diseño por ti. Con **iLogic** escribes reglas sencillas (si el eje mide más de 150 mm, el asiento mide 70) que se ejecutan solas al cambiar un parámetro o al guardar; creas **formularios** con botones y listas para que cualquiera configure un producto sin tocar el modelo; exportas PDF, DXF y STEP de forma automática; y rellenas iProperties sin escribir a mano. Con **iPart** e **iAssembly** creas familias de piezas desde una tabla, y personalizas el **Centro de contenido** con tus propias piezas de catálogo.
>
> Al terminar tendrás un configurador del eje y una exportación automática; el mismo método sirve para configurar máquinas completas.

<a id="i-ilogic"></a>

## iLogic: reglas, navegador y activadores `probado`

#### 🌳 iLogic: todas las herramientas (pestaña Administrar > iLogic)

- **Añadir regla**: crea una regla dentro del archivo actual y abre el editor.
- **Editor de reglas**: donde se escribe el código (lenguaje VB.NET simplificado).
  - ↳ **Árbol de parámetros (Modelo)**: doble clic en un parámetro y se escribe su nombre en el código.
  - ↳ **Fragmentos de código (Snippets)**: ejemplos listos por categoría.
    - ↳ *Parámetros*: leer y cambiar valores.
    - ↳ *Operaciones*: `Feature.IsActive("Agujero1") = False` suprime una operación.
    - ↳ *Componentes*: activar, sustituir o suprimir piezas de un ensamble.
    - ↳ *iProperties*: `iProperties.Value("Project", "Part Number")`.
    - ↳ *Mensajes*: `MessageBox.Show`, `InputBox`, `InputListBox`.
    - ↳ *Documento / Exportar*: guardar como PDF, DXF, STEP.
    - ↳ *Excel*: leer y escribir celdas de libros externos (GoExcel).
    - ↳ *Matemáticas y medición*: distancias, áreas, masa.
  - ↳ **Opciones**: suprimir la regla, no ejecutar automáticamente, regla rápida.
  - ↳ **Guardar y ejecutar**: prueba la regla.
- **Navegador de iLogic**: panel con pestañas.
  - ↳ **Reglas**: reglas internas del archivo.
  - ↳ **Formularios**: formularios del archivo.
  - ↳ **Reglas externas**: reglas guardadas como .iLogicVb en una carpeta común; sirven para todos los archivos (exportadores de empresa).
  - ↳ **Formularios globales**: formularios no ligados a un archivo.
- **Activadores de eventos (Event Triggers)**: qué evento ejecuta cada regla.
  - ↳ **Al abrir / antes de guardar / después de guardar / al cerrar documento.**
  - ↳ **Cambio de parámetro de usuario**: la más usada para configuradores.
  - ↳ **Cambio de iProperty, de geometría, de material.**
  - ↳ **Nuevo documento**: útil en plantillas.
- **Diseñador de formularios**: arrastra parámetros, reglas e iProperties a una ventana.
  - ↳ **Controles**: cuadro de texto, lista desplegable (parámetros multivalor), casilla, botón de regla, imagen, deslizador.
  - ↳ **Grupos y pestañas**: organización visual.
  - ↳ **Comportamiento**: ventana modal o no, ejecutar reglas al cambiar.
- **iTrigger**: botón que ejecuta todas las reglas del archivo.
- **Opciones de iLogic**: carpetas de reglas externas, nivel de seguridad, DLL adicionales.
- **Programador de tareas (Task Scheduler)**: aplicación aparte para ejecutar tareas por lotes: migrar archivos, imprimir, exportar, actualizar cientos de archivos de noche.

1. **Administrar › Navegador de iLogic** muestra Reglas, Formas y Formas globales.
2. **Administrar › Añadir regla** › nombre › se abre el editor: árbol de fragmentos (iProperties, parámetros, componentes, documentos, exportar), pestaña **Modelo** (arrastra un parámetro para escribir su nombre) y el área de código VB.NET.
3. Escribe la regla y **Guardar y ejecutar**. Por defecto se ejecuta cuando cambia un parámetro que aparece en el texto.
4. **Administrar › Activadores de evento**: ejecutar al abrir, antes de guardar, después de guardar, al cambiar iProperties, al cambiar geometría, etc.

![Navegador iLogic](../img/02_09_navegador_ilogic.jpg)

*Navegador de iLogic con la regla `Dimensionar_Eje` del eje.*

![Activadores](../img/02_10_activadores_eventos.jpg)

*Activadores de evento.*

![Grupo iLogic](../img/02_08_cinta_administrar_ilogic.jpg)

*Grupo iLogic en Administrar: Añadir regla, Navegador de iLogic, Activadores de evento, iTrigger y Editor.*

Regla real del eje (calcula el asiento, valida y escribe la descripción):

```vb
' Regla: Dimensionar_Eje  (se dispara al cambiar cualquier parametro usado aqui)
' d_eje, L_eje y d_pta vienen de Excel (parametros_reductor.xlsx): aqui solo se LEEN
L_asiento = Max(60, d_eje * 2)          ' asiento minimo = 2 x diametro
If L_eje < L_pta + L_asiento + 20 Then
    MessageBox.Show("L_eje demasiado corto para el asiento", "Validacion")
End If
iProperties.Value("Project", "Description") = "EJE Ø" & d_eje & " x " & L_eje & " mm"
iProperties.Value("Project", "Stock Number") = "SAE1045 Ø" & Ceil(d_eje + 5)
iLogicVb.UpdateWhenDone = True
```

Resultado comprobado: Descripción = `EJE Ø35 x 180 mm`, L_asiento = 70 mm.

> [!TIP]
> **Fragmentos que más vas a usar**
>
> `Parameter("Pieza:1", "L") = 200` (parámetro de un componente) · `Component.IsActive("Guarda:1") = False` (suprimir) · `Feature.IsActive("Chaflan_Esquinas") = False` · `Component.Replace("Base:1", "Base_B.ipt", True)` · `iProperties.Material = "Acero"` · `InventorVb.DocumentUpdate()` · `ThisDoc.PathAndFileName(False)`.

<a id="i-config"></a>

## Configuradores de producto y automatización de iProperties

#### 🌳 iPart e iAssembly (familias desde tabla)

- **Crear iPart**: Administrar > Crear iPart: la pieza se convierte en una familia con tabla.
  - ↳ **Pestañas**: qué varía.
    - ↳ *Parámetros*: cada columna una medida.
    - ↳ *Propiedades*: número de pieza y descripción por fila.
    - ↳ *Suprimir*: operaciones presentes o no.
    - ↳ *iMates, operaciones de trabajo, roscas*: también variables.
  - ↳ **Clave**: columnas que se eligen al colocar (por ejemplo diámetro y largo).
  - ↳ **Filas**: cada fila es un miembro de la familia y genera su propio archivo al usarse.
- **iAssembly**: lo mismo para ensambles: qué componentes, qué tamaños y qué miembros de iPart usa cada fila.
- **Colocar iPart**: al colocar en ensamble, eliges la fila por sus claves.
- **Diferencia con estados de modelo**: los estados viven en un solo archivo y se eligen como variante; la iPart genera un archivo por miembro (mejor para publicar en el Centro de contenido).

1. Define parámetros clave con valores múltiples: en fx, clic derecho en el parámetro › **Hacer multivalor** (lista desplegable: 160, 200, 250).
2. **Administrar › Añadir forma** (Formulario): arrastra parámetros, reglas (como botones) e iProperties; añade pestañas, grupos, imágenes y casillas.
3. Reglas de ensamble que fijan parámetros de las piezas, suprimen componentes según opciones y renombran archivos con `ThisDoc`.
4. Para variantes independientes: **iLogic › iCopy** o **Copiar diseño** (Vault) generan copias con nombre nuevo de todo el conjunto.

![Formulario iLogic](../img/02_11_formulario_ilogic.jpg)

*Añadir forma: el diseñador de formularios de iLogic.*

```vb
' Regla de ensamble: configurador simple
Parameter("MR-001_Base:1", "L") = Largo          ' parametro multivalor del ensamble
Component.IsActive("MR-004_Guarda:1") = ConGuarda ' booleano True/False
If Largo > 220 Then Parameter("MR-001_Base:1", "nag") = 3
iProperties.Value("Project", "Part Number") = "MR-100-" & Largo
iProperties.Value("Custom", "Configuracion") = IIf(ConGuarda, "Con guarda", "Sin guarda")
```

<a id="i-export"></a>

## Exportación automática de PDF, DXF y STEP `probado`

Así se generaron `MR-001_Base.pdf`, `MR-001_Base.stp` y `MR-100_Reductor.stp`. Ponlo como regla con activador *Después de guardar*:

```vb
' Regla: Exportar_Salidas (pieza, ensamble o dibujo)
Dim ruta As String = ThisDoc.PathAndFileName(False)   ' sin extension
Select Case ThisDoc.Document.DocumentType
  Case DocumentTypeEnum.kDrawingDocumentObject
    ThisDoc.Document.SaveAs(ruta & ".pdf", True)        ' PDF de todas las hojas
  Case DocumentTypeEnum.kPartDocumentObject, DocumentTypeEnum.kAssemblyDocumentObject
    ThisDoc.Document.SaveAs(ruta & ".stp", True)        ' STEP AP214
    If ThisDoc.Document.SubType = "{9C464203-9BAE-11D3-8BAD-0060B0CE6BB4}" Then
      Dim smcd = ThisDoc.Document.ComponentDefinition
      If Not smcd.HasFlatPattern Then smcd.Unfold : smcd.FlatPattern.ExitEdit
      smcd.DataIO.WriteDataToFile("FLAT PATTERN DXF?AcadVersion=2010&OuterProfileLayer=CONTORNO", ruta & "_desarrollo.dxf")
    End If
End Select
```

> [!WARNING]
> **Requisito**
>
> Los traductores (PDF, STEP, DWG) son complementos: si una exportación por código falla, actívalos en **Herramientas › Complementos** (en el modelo estaban descargados y por eso fallaron al primer intento).

Para opciones finas (color, resolución, protocolo STEP AP242) usa el traductor con `NameValueMap`, como en los snippets **Exportar** del editor de reglas.

<a id="i-cc"></a>

## Gestión y personalización del Centro de contenido

1. Las bibliotecas de solo lectura son de Autodesk; crea una **biblioteca de lectura/escritura** propia (Autodesk Vault Server o, en local, con el *Administrador de ADMS* o la biblioteca de escritorio: **Herramientas › Opciones de la aplicación › Contenido**).
2. Añádela al proyecto (.ipj › Bibliotecas del Centro de contenido).
3. **Administrar › Editor del Centro de contenido**: copia una familia (clic derecho › Copiar en) a tu biblioteca y edita su tabla: añade filas (tamaños), columnas (código de proveedor, precio), material.
4. Publica piezas propias: crea una pieza parametrizada, conviértela en iPart o tabla y usa **Administrar › Publicar pieza** eligiendo categoría y parámetros clave.
5. Define el nombre de archivo de los miembros (expresión con columnas) para evitar duplicados.

---

[← 3. Ensambles complejos y rendimiento](04_ensambles.md) · [🏠 Índice](../README.md) · [5. Documentación técnica 2D y manufactura →](06_dibujo.md)
