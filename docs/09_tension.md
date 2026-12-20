[← 7. Fundamentos y preparación de la geometría para FEA](08_fea-fund.md) · [🏠 Índice](../README.md) · [9. Mallado avanzado y validación numérica →](10_malla.md)

<a id="tension"></a>

# 8. Análisis estático estructural (Análisis de tensión)

**En este módulo:** [Restricciones y apoyos](#restricciones-y-apoyos) · [Cargas mecánicas](#cargas-mecanicas) · [Cargas remotas y conectores rígidos (RBE2 / RBE3)](#cargas-remotas-y-conectores-rigidos-rbe2) · [Contactos en ensambles](#contactos-en-ensambles) · [Receta completa: primer análisis estático de la base, en 12 pasos](#t-receta) · [Análisis modal (frecuencias naturales) dentro de Análisis de tensión](#t-modal) · [Análisis de estructura (vigas) para el bastidor](#t-vigas)

Se entra desde la pieza o ensamble: **Entornos › Análisis de tensión**. El ejemplo es la base MR-001.

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> **Análisis de tensión** es el FEA que viene con Inventor. Sirve para piezas y ensambles con **material lineal** (no plástico) y cargas que no cambian con el tiempo: lo que necesita el 80% de las piezas de máquinas. Aquí aprendes cada opción: crear el estudio, asignar materiales, todas las **restricciones** (fija, pasador, sin fricción), todas las **cargas** (fuerza, presión, rodamiento, momento, gravedad, aceleraciones, remota), **contactos** entre piezas de un ensamble, malla, simulación, **resultados** e **informe**. También el **análisis modal** (frecuencias naturales) y el análisis de vigas para estructuras.

#### 🌳 Cinta Análisis de tensión: botón por botón

- **Crear estudio (Create Study)**: define un análisis nuevo. Puede haber varios por pieza.
  - ↳ **Pestaña Tipo de estudio**: qué se calcula.
    - ↳ *Análisis estático*: tensiones y deformaciones bajo carga constante.
    - ↳ *Análisis modal*: frecuencias naturales y formas de vibrar.
    - ↳ *Simulación de punto único*: un caso con los valores actuales.
    - ↳ *Dimensiones paramétricas*: varias combinaciones de parámetros (tabla paramétrica).
    - ↳ *Objetivo de diseño*: mismo análisis con estados distintos.
    - ↳ *Detectar y eliminar modos de cuerpo rígido*: resuelve aunque falte alguna sujeción (útil para piezas con cargas equilibradas, pero revisa el resultado).
    - ↳ *Separar tensiones en superficies de contacto*: resultados distintos a cada lado de un contacto.
    - ↳ *Análisis de movimiento*: usa cargas exportadas de Simulación dinámica.
  - ↳ **Pestaña Modelo**: excluir cuerpos finos o componentes; estado de modelo a analizar.
  - ↳ **Pestaña Contacto**: valores para contactos automáticos.
    - ↳ *Tolerancia*: distancia máxima entre caras para considerarlas en contacto.
    - ↳ *Tipo*: unido, separación, deslizamiento...
    - ↳ *Rigidez normal y tangencial*: para contactos de muelle.
- **Materiales (Assign)**: material de análisis de cada componente.
  - ↳ **Material original**: el de la pieza.
  - ↳ **Material de sustitución**: otro solo para el análisis (probar aluminio sin cambiar la pieza).
  - ↳ **Factor de seguridad**: basado en límite elástico o en resistencia última.
- **Restricciones**: sujeciones.
  - ↳ **Fija (Fixed)**: la cara, arista o vértice no se mueve en ninguna dirección. Opción de usar componentes vectoriales: fijar solo X, Y o Z o imponer un desplazamiento.
  - ↳ **De pasador (Pin)**: en caras cilíndricas: fija o libera la dirección radial, axial y tangencial (un perno que deja girar).
  - ↳ **Sin fricción (Frictionless)**: la cara no puede atravesar ni despegar del plano, pero sí deslizar. También sirve como plano de simetría.
- **Cargas**: fuerzas aplicadas.
  - ↳ **Fuerza**: total en newtons repartida en la cara. Dirección normal, por una arista o por componentes Fx, Fy, Fz.
  - ↳ **Presión**: MPa perpendicular a la cara (fluidos, apoyo uniforme).
  - ↳ **Carga de rodamiento**: en caras cilíndricas, reparte la fuerza como la apoya un eje (más en el centro, nada en el lado opuesto).
  - ↳ **Momento**: par en N·m alrededor de un eje.
  - ↳ **Gravedad**: peso propio, con dirección.
  - ↳ **Cargas de cuerpo**: aceleración lineal y velocidad o aceleración angular (piezas girando: fuerza centrífuga).
  - ↳ **Fuerza remota / momento remoto**: aplicada en un punto fuera de la pieza y transmitida a una cara (el extremo de una palanca que no modelas).
- **Contactos**: en ensambles, cómo se tocan las piezas.
  - ↳ **Automático**: crea contactos unidos entre caras próximas.
  - ↳ **Manual**: eliges dos caras y el tipo.
    - ↳ *Unido (Bonded)*: como soldado; no se separan ni deslizan.
    - ↳ *Separación (Separation)*: pueden separarse pero no atravesarse (análisis no lineal, más lento).
    - ↳ *Deslizamiento sin separación (Sliding/No Separation)*: deslizan pero no se separan.
    - ↳ *Separación sin deslizamiento*: se separan pero no deslizan.
    - ↳ *Ajuste por contracción con o sin deslizamiento (Shrink Fit)*: interferencia entre eje y buje a presión.
    - ↳ *Muelle (Spring)*: unión elástica con rigidez normal y tangencial.
- **Preparar**: Simplificar, Buscar cuerpos finos, Superficie media, Desfase.
- **Malla**: ver módulo 9.
  - ↳ **Vista de malla**: genera y muestra la malla.
  - ↳ **Configuración de malla**: tamaño medio, mínimo, factor de modificación, ángulo de giro, malla curva.
  - ↳ **Control de malla local**: tamaño menor en caras críticas.
  - ↳ **Configuración de convergencia**: refinamiento automático.
- **Simular (Simulate)**: lanza el cálculo. "Más" muestra advertencias previas (falta material, falta carga).
- **Resultados**: el árbol se llena tras simular (ver siguiente árbol).
- **Informe (Report)**: documento HTML, DOCX o MHT.
- **Animar**: reproduce la deformación.
- **Configuración de análisis de tensión**: unidades por defecto, solucionador, opciones de gráficos.

#### 🌳 Resultados y herramientas de visualización

- **Tensión de Von Mises**: mapa de colores de la tensión equivalente. Rojo = máximo.
- **Primera tensión principal**: tracción máxima (grietas, materiales frágiles).
- **Tercera tensión principal**: compresión máxima.
- **Desplazamiento**: total y por componentes X, Y, Z.
- **Factor de seguridad**: mapa del FS mínimo; su valor más bajo es el dato clave.
- **Tensión XX, YY, ZZ, XY...**: componentes de tensión para análisis avanzados.
- **Deformación unitaria equivalente**: estiramiento del material.
- **Presión de contacto**: en ensambles, cuánto aprieta cada contacto.
- **Fuerza de reacción y momento**: en cada restricción; deben sumar lo mismo que las cargas.
- **Frecuencias (modal)**: lista de modos con su frecuencia en Hz.
- **Herramientas de visualización**: cómo mirar los resultados.
  - ↳ **Escala de deformación**: real (1:1), ajustada (exagerada para verla) o personalizada.
  - ↳ **Barra de colores**: mínimo y máximo manuales para comparar estudios o resaltar zonas sobre un umbral.
  - ↳ **Suavizado / contorno**: degradado o bandas.
  - ↳ **Mostrar máximo / mínimo**: marca el punto exacto.
  - ↳ **Sonda (Probe)**: lee el valor en puntos que eliges (para medir lejos de una singularidad).
  - ↳ **Sección / Cortar**: ver el interior.
  - ↳ **Mostrar malla, cargas, restricciones**: superponer.
  - ↳ **Comparar**: dos resultados lado a lado.
  - ↳ **Convergencia**: gráfico del resultado frente a los refinamientos de malla.

1. **Crear estudio**: tipo **Análisis estático** (o Análisis modal), simulación de un punto o paramétrica; pestaña Contacto (tolerancia y tipo por defecto en ensambles); Modelo (excluir cuerpos finos o usar estado de modelo FEA).
2. **Asignar** material si el de la pieza no tiene propiedades de resistencia.
3. **Restricciones**: Fijas, De pasador (rotación libre), Sin fricción (apoyo que permite deslizar en el plano).
4. **Cargas**: Fuerza, Presión, Rodamiento, Momento, Gravedad, Cargas de cuerpo (aceleración lineal y angular = centrífuga), Fuerza remota.
5. En ensambles, **Contactos** automáticos o manuales.
6. **Vista de malla** y configuración, **Simular**, revisar resultados e **Informe**.

![Entorno análisis](../img/09_01_entorno_analisis_tension.jpg)

*Entrada al entorno de análisis.*

![Crear estudio](../img/09_02_dialogo_crear_estudio.jpg)

*Crear estudio: tipo de análisis, objetivo de diseño, propiedades de contacto.*

![Estudio creado](../img/09_03_estudio_creado.jpg)

*Estudio creado: árbol con Material, Restricciones, Cargas, Contactos, Malla y Resultados; cinta Análisis completa.*

![Configuración del análisis de tensión](../img/09_19_config_analisis_tension.jpg)

*Configuración de análisis de tensión: unidades, opciones de resolución y gráficos por defecto.*

<a id="restricciones-y-apoyos"></a>

## Restricciones y apoyos

1. **Fijas**: selecciona la cara trasera de la placa (la que apoya en la estructura). Opción *Usar componentes vectoriales* para fijar solo X, Y o Z (desplazamiento impuesto).
2. **De pasador**: en caras cilíndricas (los 4 agujeros): fija radial, axial o tangencial por separado. Simula un perno.
3. **Sin fricción**: cara plana que puede deslizar en su plano pero no despegarse. Úsala también como **simetría**: modela media pieza y pon Sin fricción en el plano de corte.

![Restricción fija](../img/09_04_dialogo_restriccion_fija.jpg)

*Restricción fija.*

![Pasador](../img/09_10_restriccion_pasador.jpg)

*Restricción de pasador: radial, axial y tangencial.*

![Sin fricción](../img/09_11_restriccion_sin_friccion.jpg)

*Restricción sin fricción.*

<a id="cargas-mecanicas"></a>

## Cargas mecánicas

| Carga | Selección | Ejemplo en la base |
|---|---|---|
| Fuerza | Cara, arista o vértice; dirección (normal por defecto, o con vector) | 5 000 N sobre la cara superior del alojamiento |
| Presión | Cara; siempre normal, uniforme | 2 MPa en la cara anular |
| Rodamiento | Cara cilíndrica; carga distribuida sinusoidal como la de un eje | 3 000 N radial en el agujero del eje |
| Momento | Cara; eje y magnitud | Par de 150 N·m en el agujero |
| Gravedad | Dirección y valor (9 810 mm/s²) | Peso propio |
| Cargas de cuerpo | Aceleración lineal y velocidad/aceleración angular (centrífuga) | Rotor girando a 1 500 rpm |
| Fuerza remota | Cara y punto de aplicación fuera del sólido | Fuerza en el extremo del eje transmitida a la base |

![Fuerza](../img/09_05_dialogo_fuerza.jpg)

*Fuerza: ubicación, dirección y magnitud (>> para componentes vectoriales).*

![Presión](../img/09_12_carga_presion.jpg)

*Presión.*

![Rodamiento](../img/09_13_carga_rodamiento.jpg)

*Carga de rodamiento.*

![Momento](../img/09_14_carga_momento.jpg)

*Momento.*

![Gravedad](../img/09_15_carga_gravedad.jpg)

*Gravedad.*

![Cargas de cuerpo](../img/09_16_cargas_cuerpo_centrifuga.jpg)

*Cargas de cuerpo: lineal y angular (centrífuga).*

<a id="cargas-remotas-y-conectores-rigidos-rbe2"></a>

## Cargas remotas y conectores rígidos (RBE2 / RBE3)

1. **Fuerza remota**: elige la cara que recibe la carga y escribe las coordenadas del punto donde actúa (o selecciona un punto de trabajo). Inventor genera el momento equivalente sobre la cara.
2. En Stress Analysis la conexión es rígida (equivale a un RBE2: la cara no se deforma). En Inventor Nastran eliges **RBE2** (rígido, añade rigidez) o **RBE3** (interpolación, distribuye la carga sin rigidizar, más realista para cargas en agujeros).

![Fuerza remota](../img/09_17_fuerza_remota.jpg)

*Fuerza remota con punto de aplicación.*

<a id="contactos-en-ensambles"></a>

## Contactos en ensambles

1. **Análisis › Contactos › Automático** detecta caras a menos de la tolerancia (definida al crear el estudio) y crea contactos **Unido**.
2. **Manual** para elegir el tipo: **Unido** (soldado), **Separación** (pueden separarse, no penetrar; no lineal), **Deslizamiento/Sin separación**, **Separación sin deslizamiento**, **Ajuste por contracción con o sin deslizamiento** (interferencia: eje-buje a presión), **Muelle** (rigidez normal y tangencial).
3. Ajuste de tolerancia: si dos piezas con holgura de 0,2 mm deben tocar, sube la tolerancia de contacto por encima de 0,2 mm al crear el estudio.
4. Penetración: con contactos no lineales revisa que la deformada no muestre piezas atravesándose; si ocurre, refina la malla local en la zona de contacto.
5. **Unido con desfase** (Offset Bonded) existe en Nastran para unir caras separadas sin modelar el hueco.

![Asignar materiales](../img/09_18_asignar_materiales.jpg)

*Asignar materiales: material original, material de sustitución y factor de seguridad base (fluencia o resistencia última).*

<a id="t-receta"></a>

## Receta completa: primer análisis estático de la base, en 12 pasos

1. Abre `MR-001_Base.ipt` y comprueba en iProperties > Física que el material es Acero (si sale "Genérico", asígnalo: sin límite elástico no hay factor de seguridad).
2. **Entornos › Análisis de tensión** › **Crear estudio** › Análisis estático, simulación de punto único › Aceptar.
3. **Materiales** › confirma Acero y factor de seguridad sobre límite elástico.
4. **Fija** › selecciona la cara inferior de la placa (la que apoya en la bancada). Si en realidad va atornillada por los 4 agujeros, usa **De pasador** en las caras de los agujeros y **Sin fricción** en la cara inferior: es más realista y evita tensiones falsas en el borde.
5. **Carga de rodamiento** › cara cilíndrica del agujero del eje › 3 000 N en la dirección radial del esfuerzo de la transmisión.
6. **Gravedad** › −Z, si el peso propio importa (en esta base es despreciable frente a 3 000 N).
7. **Configuración de malla** › tamaño medio 0,08, malla curva activada › **Vista de malla**. Comprueba que hay al menos 2 o 3 elementos en el espesor de la pared del alojamiento.
8. **Control de malla local** › empalme de la base del alojamiento › 1,5 mm (zona donde se espera el máximo).
9. **Configuración de convergencia** › 3 refinamientos h, criterio 10%, resultado Von Mises.
10. **Simular**. Lee el aviso del cuadro antes de ejecutar.
11. Mira en este orden: **desplazamiento** (deformada creíble, décimas o centésimas de mm), **fuerzas de reacción** (suman 3 000 N), **Von Mises** (dónde está el máximo), **factor de seguridad** mínimo y **gráfico de convergencia** (plano).
12. Compara con el cálculo a mano del módulo 14 (orden de 3,5 MPa en flexión del alojamiento). Si coincide en orden de magnitud, genera el **Informe**.

> [!TIP]
> **Por qué la receta usa Pasador + Sin fricción y no Fija**
>
> Fija hace infinitamente rígida la cara. El borde de la cara fijada siempre muestra una tensión alta que no existe en la realidad (singularidad de restricción). Con apoyos realistas el máximo aparece donde de verdad está: en el empalme del alojamiento.

<a id="t-modal"></a>

## Análisis modal (frecuencias naturales) dentro de Análisis de tensión

1. Crear estudio › tipo **Análisis modal**. Número de modos (8 por defecto) y rango de frecuencia opcional.
2. Restricciones iguales a las reales (sin restricciones calcula modos libres: los 6 primeros saldrán a 0 Hz, son movimientos de cuerpo rígido).
3. Simular. En Resultados aparece cada modo con su frecuencia; anímalos para ver cómo vibra la pieza.
4. Regla práctica: la primera frecuencia propia debe quedar al menos un 20–30% lejos de la frecuencia de excitación (motor a 1 500 rpm = 25 Hz; engranes: dientes × rpm / 60).

<a id="t-vigas"></a>

## Análisis de estructura (vigas) para el bastidor

#### 🌳 Análisis de estructura: opciones

- **Crear simulación**: estático o modal.
- **Restricciones**: fija, pasador, flotante (deslizante) en nudos o a lo largo de vigas.
- **Cargas**: fuerza, momento, carga continua (N/m a lo largo de una viga), gravedad.
- **Conexiones**: rígidas por defecto; liberaciones para simular uniones articuladas.
- **Propiedades de vigas**: sección y material desde el Centro de contenido; se pueden editar.
- **Resultados**: diagramas por viga.
  - ↳ **Desplazamiento**: deformada.
  - ↳ **Fuerzas internas**: axil Fx, cortantes Fy/Fz.
  - ↳ **Momentos**: flector My/Mz y torsor Mx.
  - ↳ **Tensiones normales, de corte y de torsión**: por viga.
- **Diagrama de viga**: gráfico a lo largo de cada miembro.
- **Informe**: igual que en tensión.

**Entornos › Análisis de estructura** en un ensamble del Generador de estructuras. Cada perfil se calcula como viga (mucho más rápido que sólidos).

---

[← 7. Fundamentos y preparación de la geometría para FEA](08_fea-fund.md) · [🏠 Índice](../README.md) · [9. Mallado avanzado y validación numérica →](10_malla.md)
