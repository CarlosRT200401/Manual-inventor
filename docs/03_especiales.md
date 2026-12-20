[← 1. Modelado de piezas de nivel avanzado](02_piezas.md) · [🏠 Índice](../README.md) · [3. Ensambles complejos y rendimiento →](04_ensambles.md)

<a id="especiales"></a>

# 2. Chapa, estructuras, tuberías y Design Accelerator

**En este módulo:** [Chapa metálica: reglas, factor K y alivios `probado`](#c-reglas) · [Cara, pestaña, redondeo de esquina y dobladillo `probado`](#c-operaciones) · [Desarrollo (Flat Pattern) y exportación a DXF `probado`](#c-desarrollo) · [Transición por pestaña solevada](#c-solevada) · [Generador de estructuras (Frame Generator) `probado`](#e-frame) · [Tubos y tuberías, cable y arnés](#e-tuberias) · [Design Accelerator `probado`](#e-da) · [Centro de contenido `probado`](#e-cc)

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> Inventor tiene **entornos especializados** que hacen en minutos lo que a mano llevaría horas. Con **chapa metálica** diseñas piezas plegadas (guardas, cajas, soportes) y obtienes el **desarrollo plano** exacto para cortar con láser y plegar, con el factor K y los alivios calculados solos. Con el **Generador de estructuras** dibujas un esqueleto de líneas y Inventor coloca perfiles normalizados (tubos, IPE, angulares), los corta a inglete y saca la lista de cortes. Con **Tubos y tuberías** y **Cable y arnés** enrutas tuberías, mangueras y cables dentro del ensamble. Con **Design Accelerator** calculas y generas engranajes, ejes, rodamientos, uniones atornilladas, chavetas y resortes según norma. El **Centro de contenido** es una biblioteca con miles de tornillos, tuercas, arandelas, rodamientos y perfiles listos para insertar.
>
> Al terminar podrás diseñar la guarda, el bastidor y la transmisión del reductor con elementos normalizados y calculados, y pasar los planos de corte al taller.

<a id="c-reglas"></a>

## Chapa metálica: reglas, factor K y alivios `probado`

#### 🌳 Valores por defecto de chapa (Sheet Metal Defaults)

- **Usar regla de espesor**: si está marcado manda el espesor de la regla; si no, escribes el espesor de esta pieza.
- **Regla de chapa (Sheet Metal Rule)**: conjunto de valores guardado con nombre (por ejemplo "Acero 2 mm"). Botón lápiz para editarla.
  - ↳ **Pestaña Chapa**: material y espesor.
    - ↳ *Material*: el de la chapa.
    - ↳ *Espesor*: el de la plancha.
    - ↳ *Distancia de separación (Gap)*: holgura entre caras en esquinas.
    - ↳ *Estilo de desarrollo*: método de cálculo del desarrollo.
      - ↳ *Factor K lineal*: posición de la fibra neutra (0,3 a 0,5 típico; 0,44 por defecto). Más bajo = más estiramiento.
      - ↳ *Tabla de plegado*: valores medidos en tu plegadora para cada espesor y radio. El método más exacto.
      - ↳ *Ecuación personalizada*: fórmula propia.
  - ↳ **Pestaña Plegado**: cómo se doblan las esquinas.
    - ↳ *Radio*: radio interior del plegado (normalmente igual al espesor).
    - ↳ *Forma de alivio*: corte en la esquina para que la chapa no se rasgue: rectangular, redondo o ninguno.
    - ↳ *Anchura / profundidad de alivio*: tamaño del corte.
    - ↳ *Transición de plegado*: ninguna, intersección, línea recta, arco, recorte.
  - ↳ **Pestaña Esquina**: esquinas donde se juntan tres caras: forma del alivio, tamaño.
- **Estilo de desarrollo**: puede diferir de la regla para esta pieza.

1. **Archivo › Nuevo › Sheet Metal (mm).ipt**, o en una pieza normal **Modelo 3D › Convertir en chapa**.
2. **Chapa › Valores por defecto de chapa**: elige la **Regla de chapa**, material y espesor (o desmarca *usar espesor de la regla* y escribe el tuyo: 2 mm).
3. Botón lápiz (editar regla) abre el Editor de estilos de chapa:
   - **Chapa**: espesor, separación (gap) y **regla de desarrollo**: *Factor K* (lineal, típico 0,33 a 0,44), tabla de plegado o ecuación.
   - **Plegado**: radio de plegado (habitual = espesor), forma del **alivio de plegado** (rectangular, redondo, ninguno) con ancho, profundidad y mínimo restante.
   - **Esquina**: forma del **alivio de esquina** (cuadrado, redondo, soldadura, intersección lineal, desgarre) y tamaño, para esquinas de 2 y 3 pliegues.
4. Guarda la regla en el estilo de la plantilla para no repetir.

![Pestaña Chapa](../img/05_01_pestana_chapa.jpg)

*Pestaña Chapa: Cara, Pestaña de contorno, Pestaña solevada, Pestaña, Dobladillo, Plegado, Pliegue, Corte, Punzonado, Desplegar/Replegar, Crear desarrollo.*

![Valores de chapa](../img/05_02_valores_chapa.jpg)

*Valores por defecto de chapa: regla, material, espesor y regla de desarrollo.*

> [!TIP]
> **Factor K, en concreto**
>
> Ubica la fibra neutra: longitud de plegado = (π/180) · ángulo · (R + K·t). Con R = t = 2 mm, 90° y K = 0,44: 1,571 · (2 + 0,88) = 4,52 mm. Pide al taller su K real (o su tabla de plegado) y cárgalo en la regla.

<a id="c-operaciones"></a>

## Cara, pestaña, redondeo de esquina y dobladillo `probado`

#### 🌳 Pestaña Chapa: todas las operaciones

- **Cara (Face)**: crea la primera pared desde un perfil cerrado (como una extrusión de espesor fijo).
- **Pestaña de contorno (Contour Flange)**: desde un perfil abierto (una "U", una "L") crea la chapa ya doblada con radios automáticos. La forma más rápida de hacer canales y perfiles.
  - ↳ **Perfil**: línea abierta.
  - ↳ **Arista**: opcional, para extender a lo largo de una arista.
  - ↳ **Extensión**: distancia, desde-hasta, ancho.
- **Pestaña (Flange)**: dobla una pared desde una arista.
  - ↳ **Aristas**: una o varias; modo bucle para todo el contorno.
  - ↳ **Altura**: distancia y desde dónde medirla (exterior, interior, tangente).
  - ↳ **Ángulo**: 90° por defecto.
  - ↳ **Posición del plegado**: dentro de la cara, desde la cara, fuera de la cara, tangente.
  - ↳ **Ancho**: arista completa, ancho, desfase, desde-hasta.
- **Dobladillo (Hem)**: pliega el borde sobre sí mismo para eliminar filos: simple, gota, enrollado, doble.
- **Pliegue (Bend)**: une dos caras separadas con un plegado.
- **Plegado (Fold)**: dobla una cara existente a lo largo de una línea de boceto.
- **Redondeo de esquina (Corner Round)**: redondea las esquinas vivas del contorno.
- **Chaflán de esquina**: achaflana esas esquinas.
- **Unión de esquina (Corner Seam)**: cierra o define la junta entre dos pestañas adyacentes (solapada, a tope, simétrica).
- **Rasgado (Rip)**: abre una chapa cerrada (por ejemplo un tubo de chapa) para poder desarrollarla.
- **Corte (Cut)**: corta un perfil a través de la chapa; opción "cortar a través del pliegue" para que el agujero se mantenga al desarrollar.
- **Herramienta de punzonado (Punch Tool)**: inserta formas normalizadas (persianas, embuticiones, agujeros especiales) desde una biblioteca .ide.
- **Pestaña solevada (Lofted Flange)**: transición entre dos perfiles (rectángulo a círculo) con plegado por facetas o conformado.
- **Pestaña de contorno enrollada (Contour Roll)**: chapa curvada por rodillos alrededor de un eje.
- **Desdoblar / Redoblar (Unfold/Refold)**: desdobla temporalmente para añadir un corte sobre la chapa plana y luego vuelve a doblar.
- **Convertir en chapa**: transforma una pieza normal de espesor uniforme en chapa.
- **Crear desarrollo (Flat Pattern)**: genera la chapa plana (ver siguiente apartado).

1. **Cara**: boceto rectangular 180 x 120 › **Chapa › Cara**. Toma el espesor de la regla.
2. **Pestaña**: selecciona 3 aristas superiores (Ctrl para varias) › altura 40 mm, ángulo 90°. Opciones: medida desde intersección exterior/interior, posición del plegado (dentro, fuera, tangente), anchura (arista, desfase, de...a). Las esquinas se cierran con el alivio de la regla.
3. **Redondeo de esquina** y **Chaflán de esquina** para matar aristas vivas.
4. **Dobladillo**: simple, gota de agua, enrollado o doble.
5. **Corte** (con boceto, puede atravesar el plegado con *Cortar a través del plegado*) y **Punzonado** (iFeatures de biblioteca).

![Cara](../img/05_03_dialogo_cara.jpg)

*Cara: perfil, desfase y opciones de plegado.*

![Pestaña](../img/05_04_dialogo_pestana.jpg)

*Pestaña: aristas, altura, ángulo y pestañas de forma/esquina.*

![Redondeo](../img/05_05_dialogo_redondeo_esquina.jpg)

*Redondeo de esquina.*

![Dobladillo](../img/05_06_dialogo_dobladillo.jpg)

*Dobladillo: tipo, separación y longitud.*

![Guarda de chapa](../img/05_09_guarda_3d.jpg)

*Guarda MR-004 terminada.*

<a id="c-desarrollo"></a>

## Desarrollo (Flat Pattern) y exportación a DXF `probado`

#### 🌳 Desarrollo: lo que puedes hacer sobre la chapa plana

- **Editar orientación del desarrollo**: qué cara queda arriba y alineación horizontal o vertical.
- **Extensión del desarrollo**: tamaño del rectángulo envolvente (para comprar plancha).
- **Guardar copia como (DXF/DWG)**: exporta el contorno para láser.
  - ↳ **Capas**: contorno exterior, interior, líneas de plegado arriba/abajo, punzonados. Puedes apagar o renombrar capas según tu máquina.
  - ↳ **Versión de archivo**: versión de AutoCAD.
  - ↳ **Convertir splines a polilíneas**: para máquinas que no leen splines.
- **Notas de plegado en el plano**: dirección, ángulo y radio de cada plegado en el dibujo del desarrollo.
- **Tabla de plegados**: en el plano, lista de plegados con su orden.

1. **Chapa › Crear desarrollo**. Se abre la pestaña Desarrollo y aparece el nodo *Desarrollo* en el navegador.
2. Revisa **Extensiones** (largo x ancho de la plancha): en el modelo, 193 x 216,5 mm.
3. **Orden de plegado** y **Orientación** (alinear horizontal, cara A/B, invertir) en la pestaña Desarrollo.
4. Exporta: clic derecho en *Desarrollo* › **Guardar copia como** › DXF. Asigna capas (contorno exterior, perfiles interiores, líneas de plegado arriba/abajo) y versión de AutoCAD; desactiva capas de tangencias.
5. Para el plano, coloca una vista del desarrollo y **Anotar › Notas de plegado** y tabla de plegado.

![Desarrollo](../img/05_11_desarrollo.jpg)

*Desarrollo de la guarda, exportado a `MR-004_Guarda_desarrollo.dxf`.*

Cadena de opciones DXF usada en la exportación automática (también sirve en iLogic):

```
FLAT PATTERN DXF?AcadVersion=2010&OuterProfileLayer=CONTORNO&InteriorProfilesLayer=INTERIOR
&BendUpLayer=PLIEGUE_ARRIBA&BendDownLayer=PLIEGUE_ABAJO&InvisibleLayers=IV_TANGENT;IV_ROLL_TANGENT;IV_ROLL
```

<a id="c-solevada"></a>

## Transición por pestaña solevada

1. Pieza de chapa con dos bocetos en planos paralelos: rectángulo 100 x 80 y círculo Ø60 a 120 mm.
2. **Chapa › Pestaña solevada**: selecciona ambos perfiles. Salida **Plegado conformado** (cono suave, para rolado) o **Plegado en prensa** (facetado: define tolerancia de cuerda, ángulo o distancia de faceta).
3. Cierra con **Separar** (Rip) para que pueda desarrollarse: **Chapa › Rasgar** por un punto o arista.
4. Crear desarrollo: verás las líneas de plegado de cada faceta.

![Transición](../img/05_13_transicion_3d.jpg)

*MR-005: secciones preparadas para la pestaña solevada.*

> [!TIP]
> **Nota**
>
> La API de esta versión rechazó crear la pestaña solevada por código; desde la interfaz funciona como se describe.

<a id="e-frame"></a>

## Generador de estructuras (Frame Generator) `probado`

#### 🌳 Pestaña Diseño > Estructura: Generador de estructuras

- **Insertar (Insert Frame)**: coloca perfiles sobre líneas de un esqueleto.
  - ↳ **Selección de miembro**: familia del perfil.
    - ↳ *Norma*: ISO, DIN, ANSI...
    - ↳ *Familia*: tubo cuadrado, IPE, UPN, angular, redondo...
    - ↳ *Tamaño*: por ejemplo 40x40x3.
    - ↳ *Material y aspecto*: del perfil.
  - ↳ **Orientación**: giro del perfil y desfase horizontal/vertical respecto a la línea, punto de anclaje (centro, esquinas).
  - ↳ **Ubicación**: aristas o dos puntos donde se coloca cada miembro.
  - ↳ **Nombre de archivos**: dónde guardar cada perfil.
- **Cambiar (Change)**: sustituye tamaño o familia de miembros ya colocados.
- **Inglete (Miter)**: corta dos miembros a 45° en la unión; separación de corte y bisectriz.
- **Muesca (Notch)**: corta un perfil con la forma del otro (uniones en "T" de tubos).
- **Recortar/Alargar a cara**: termina miembros contra una cara.
- **Recortar a estructura (Trim to Frame)**: termina dos miembros uno contra otro.
- **Alargar o acortar miembro**: ajusta el largo con un valor.
- **Remate de extremo (End Treatment)**: placas de cierre en extremos.
- **Reutilizar (Reuse)**: un mismo miembro en otro sitio sin crear archivo nuevo.
- **Actualizar**: tras cambiar el esqueleto, recalcula los perfiles.
- **Información de miembro**: longitud, cortes, ángulos (para la lista de cortes).
- **Análisis de estructura (Entornos)**: cálculo por vigas: cargas, apoyos, diagramas de momento y cortante, deformada.

1. **Esqueleto**: pieza con un boceto 3D o 2D de líneas (ejes de los perfiles). En el modelo, `MR-200_Esqueleto_Bastidor.ipt`: caja 600 x 400 x 500 con parámetros `L_b`, `W_b`, `H_b`. Colócala en un ensamble y guárdalo.
2. **Diseño › Insertar estructura**: norma (ISO, DIN, ANSI), familia (tubo cuadrado, IPE, UPN, ángulo), tamaño, material y orientación (girar, desfase, alinear). Selecciona líneas o arrastra ventana.
3. Te pedirá nombres de archivo: cada miembro es una pieza en una subcarpeta.
4. Uniones: **Inglete** (miter) entre dos miembros, **Recortar/Alargar** a cara, **Recortar a estructura**, **Muesca** (notch: copia el perfil de uno en otro, en T), **Unión en esquina** y **Remate** (end caps).
5. **Reutilizar**: usa el mismo miembro en otra línea paralela sin duplicar archivos.
6. **Lista de corte**: en el plano coloca la lista de piezas con las propiedades *G_L* (longitud) y ángulos de corte; o en el ensamble **Lista de materiales › columnas G_L**. Análisis de estructura (vigas) en **Entornos › Análisis de estructura**.

![Esqueleto bastidor](../img/07_01_esqueleto_bastidor.jpg)

*Esqueleto de líneas en el ensamble del bastidor.*

![Insertar estructura](../img/07_02_insertar_estructura.jpg)

*Panel Insertar estructura: norma, familia, tamaño, material, orientación.*

> [!TIP]
> **Truco**
>
> Parametriza el esqueleto, no los perfiles: cambia `H_b` y todos los miembros, ingletes y la lista de corte se actualizan.

<a id="e-tuberias"></a>

## Tubos y tuberías, cable y arnés

#### 🌳 Tubos y tuberías (Tube & Pipe)

- **Ejecuciones (Runs)**: contenedor de las tuberías dentro del ensamble.
- **Estilos de tubos y tuberías**: material, norma, diámetro, tipo de unión (soldada, roscada, con brida) y accesorios por defecto.
- **Nueva ruta (Route)**: dibuja el recorrido.
  - ↳ **Modo automático**: Inventor propone codos a 90° o 45° entre dos puntos.
  - ↳ **Modo manual**: vas punto a punto con la brújula 3D.
  - ↳ **Ruta flexible**: para mangueras (curva suave con longitud).
- **Poblar ruta**: coloca tubos y codos según el estilo.
- **Insertar accesorio**: válvulas, bridas, tes desde el Centro de contenido.
- **Conectar accesorios**: une extremos.
- **Informe ISOGEN**: isométricos de tubería para fabricación.
- **Cable y arnés (Cable & Harness)**: cables, mazos y cintas planas: conectores con pines, longitud real de cada cable, lista de corte y planos de mazo (Nailboard).

Ambos están instalados (complementos "Sistemas enrutados"). Se activan desde un ensamble **guardado**, en **Entornos**.

### Tubos y tuberías

1. **Entornos › Tubos y tuberías**: crea el subensamble *Tuberías* y un primer *Recorrido*.
2. Elige **Estilo de tubería** (material, norma, radio de curvado, accesorios por defecto): **Estilos de tubos y tuberías**.
3. **Nueva ruta** › **Ruta**: selecciona el punto de conexión inicial (un conector o un círculo) y luego el final; Inventor propone recorridos ortogonales (usa los manipuladores para cambiarlos). Para manguera usa el tipo flexible.
4. **Colocar accesorio** (codos, tes, bridas del Centro de contenido) y **Poblar** para generar tubos y accesorios reales.
5. Informes ISOGEN y planos de tubería con tablas de recorrido.

### Cable y arnés

1. Los conectores deben ser piezas con **pines** definidos (**Arnés › Colocar pin** en la pieza).
2. **Entornos › Cable y arnés** crea el subensamble arnés.
3. **Crear cable** (de pin a pin, eligiendo tipo de cable de la biblioteca), **Crear segmento** (trayectoria por puntos de trabajo) y **Enrutar** automática o manual.
4. **Lista de conexiones** (import/export CSV), **Cinta plana** y **Tablero de clavos** (nailboard) para el plano de fabricación.

![Pestaña Entornos](../img/06_10_pestana_entornos.jpg)

*Pestaña Entornos del ensamble: Tubos y tuberías, Cable y arnés, Simulación dinámica, Análisis de tensión, Análisis de estructura, Inventor Studio, BIM.*

<a id="e-da"></a>

## Design Accelerator `probado`

#### 🌳 Design Accelerator: qué calcula cada generador

- **Uniones atornilladas (Bolted Connection)**: coloca tornillo, arandelas y tuerca en agujeros, con la longitud correcta. Pestaña cálculo: precarga, cizalla, presión en rosca.
- **Pasadores / chavetas / estrías**: dimensiona por norma y calcula presión admisible.
- **Ejes (Shaft)**: dibuja un eje por tramos (cilindro, cono, chaflán, ranura de anillo, chavetero, rosca). Pestaña cálculo: apoyos, cargas, diagramas de momento flector y deflexión.
- **Engranajes rectos (Spur Gears)**: módulo, número de dientes, ancho, ángulo de presión, desplazamiento del perfil; calcula resistencia según ISO 6336 o DIN 3990 y genera la geometría del diente.
- **Engranajes helicoidales, cónicos, sinfín**: igual para otros tipos.
- **Rodamientos (Bearing)**: elige por diámetro y calcula vida L10 a partir de carga y velocidad.
- **Correas y cadenas**: transmisiones por correa en V, dentada o cadena de rodillos con tensores.
- **Levas**: disco, lineal o cilíndrica a partir de una ley de movimiento.
- **Resortes**: compresión, tracción, torsión y Belleville, con cálculo de fuerzas y fatiga.
- **Uniones soldadas**: cálculo de cordones.
- **Calculadoras (sin geometría)**: tolerancias y ajustes, uniones por presión, frenos, potencia, tornillos de potencia.
- **Manual del ingeniero (Engineer's Handbook)**: teoría y fórmulas de cada cálculo.

Generadores con cálculo según norma que crean las piezas por ti. Requieren un ensamble guardado. Todos tienen pestaña **Diseño** (geometría) y **Cálculo** (verificación, resultados en HTML con el botón de informe).

| Generador | Dónde | Datos de entrada clave | Qué entrega |
|---|---|---|---|
| Engranaje recto / helicoidal | Diseño › Engranaje recto | Módulo, dientes, distancia entre centros, ángulo de presión y hélice, ancho | Dos engranajes, cálculo de resistencia (ISO 6336/AGMA) y vida |
| Eje | Diseño › Eje | Secciones (cilindros, conos, polígonos), chaveteros, ranuras, chaflanes; apoyos y cargas | Eje modelado, diagramas de momento, deflexión y tensión |
| Conexión por perno | Diseño › Conexión por perno | Plano inicial, posición, terminación, diámetro, tornillo + arandelas + tuerca | Agujeros + tornillería del Centro de contenido; cálculo de precarga y fatiga |
| Rodamiento | Diseño › Rodamiento | Cara cilíndrica del eje y plano de inicio; filtro por tipo y diámetro | Rodamiento de catálogo; cálculo de vida L10 |
| Resorte (compresión, extensión, torsión, Belleville) | Diseño › Compresión | Eje, cara inicial, longitudes, diámetro de alambre, material | Resorte modelado, fuerzas de trabajo y comprobación |
| Chaveta / ranuras | Diseño › Chaveta | Eje, cubo, norma de chaveta | Chavetero en eje y cubo + chaveta |
| Correas, cadenas, levas, juntas tóricas, pasadores | Diseño | Según generador | Componente + cálculo |

![Engranajes rectos](../img/06_12_da_engranajes_rectos.jpg)

*Engranajes rectos: módulo 2, 23/57 dientes, distancia entre centros 80 mm.*

![Generador de ejes](../img/06_14_da_eje.jpg)

*Generador de ejes.*

![Conexión por perno](../img/06_15_da_conexion_perno.jpg)

*Conexión por perno: tipo pasante o ciego, posición lineal/concéntrica/punto.*

![Rodamiento](../img/06_16_da_rodamiento.jpg)

*Generador de rodamientos.*

![Resorte](../img/06_17_da_resorte_compresion.jpg)

*Resorte de compresión.*

![Chaveta](../img/06_18_da_chaveta.jpg)

*Chaveta paralela.*

![Pestaña Diseño](../img/06_09_pestana_diseno_accelerators.jpg)

*Pestaña Diseño del ensamble: Generador de estructuras a la izquierda y Design Accelerator a la derecha.*

<a id="e-cc"></a>

## Centro de contenido `probado`

#### 🌳 Centro de contenido (Content Center)

- **Colocar desde el Centro de contenido**: en ensamble, Colocar > Colocar desde el Centro de contenido.
  - ↳ **Árbol de categorías**: Fijaciones (pernos, tuercas, arandelas, pasadores), Perfiles estructurales, Ejes, Rodamientos, Tubos y tuberías, Piezas de molde...
  - ↳ **Filtros**: norma (ISO, DIN, ANSI, JIS), por ejemplo solo ISO.
  - ↳ **Vista de tabla**: elegir tamaño y longitud en una tabla.
  - ↳ **AutoDrop**: arrastras el tornillo a un agujero y él solo detecta el diámetro y la longitud.
  - ↳ **Como personalizado / como estándar**: estándar = archivo de solo lectura compartido; personalizado = copia editable.
- **Editor del Centro de contenido**: crear bibliotecas propias de solo lectura o lectura-escritura con tus piezas de catálogo.
- **Publicar pieza**: convierte una iPart o pieza paramétrica tuya en familia del Centro de contenido.
- **Actualizar**: refresca piezas cuando la biblioteca cambia de versión.

1. **Ensamblar › Insertar desde el Centro de contenido**.
2. Navega por categorías (Elementos de fijación › Pernos › Cabeza hexagonal) o usa la búsqueda y filtros de norma (ISO 4017, DIN 933...).
3. Elige tamaño y longitud en la pestaña Tabla; marca **AutoDrop** para colocarlo arrastrando sobre un agujero (detecta diámetro y longitud).
4. **Como estándar** (archivo en la carpeta del Centro de contenido, compartido) o **Como personalizado** (copia propia editable).

![Centro de contenido](../img/06_19_centro_contenido_insertar.jpg)

*Navegador del Centro de contenido.*

---

[← 1. Modelado de piezas de nivel avanzado](02_piezas.md) · [🏠 Índice](../README.md) · [3. Ensambles complejos y rendimiento →](04_ensambles.md)
