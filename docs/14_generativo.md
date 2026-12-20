[← 12. Optimización paramétrica y de forma](13_optimizacion.md) · [🏠 Índice](../README.md) · [14. Post-procesamiento y validación de resultados →](15_post.md)

<a id="generativo"></a>

# 13. Diseño generativo y estructuras avanzadas (Inventor → Fusion)

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> El **diseño generativo** es el paso siguiente a la optimización topológica: en lugar de pedir "quita material de este bloque", le dices al programa **qué debe conectar**, **qué espacio no puede ocupar**, **qué cargas** soporta y **cómo se fabricará**, y la nube calcula decenas de soluciones distintas con varios materiales y procesos (impresión 3D, fresado de 3 y 5 ejes, fundición, corte 2D). Tú eliges comparando masa, coste, factor de seguridad y desplazamiento. En el ecosistema de Autodesk vive en **Fusion**; desde Inventor envías la geometría con la pestaña **Fusion** o con STEP y traes el resultado de vuelta.

#### 🌳 Fusion > Diseño generativo: todas las opciones

- **Configuración del estudio**: tipo de estudio generativo y unidades.
- **Espacio de diseño (Design Space)**: dónde puede y no puede haber material.
  - ↳ **Conservar geometría (verde)**: cuerpos que deben quedar tal cual: aros de agujeros, bridas, caras de apoyo.
  - ↳ **Geometría de obstáculo (rojo)**: zonas prohibidas: espacio del eje, de la llave para apretar tornillos, otras piezas.
    - ↳ *Desfase de obstáculo*: holgura alrededor de los obstáculos.
  - ↳ **Forma inicial (Starting Shape)**: opcional; una forma de partida que el solver modifica.
  - ↳ **Plano de simetría**: soluciones simétricas.
- **Casos de carga (Load Cases)**: cada situación de trabajo con sus restricciones y cargas.
  - ↳ **Restricciones**: fija, pasador, sin fricción, desplazamiento impuesto.
  - ↳ **Cargas**: fuerza, presión, momento, carga de rodamiento, fuerza remota, gravedad.
  - ↳ **Varios casos**: el resultado debe resistir todos por separado.
- **Objetivos (Objectives)**: qué buscar.
  - ↳ **Minimizar masa**: con un factor de seguridad objetivo (por ejemplo 2).
  - ↳ **Maximizar rigidez**: con un objetivo de masa.
  - ↳ **Límites**: desplazamiento máximo, frecuencia mínima (en algunas versiones).
- **Fabricación (Manufacturing)**: restricciones de proceso; puedes marcar varios a la vez y obtendrás soluciones para cada uno.
  - ↳ **Sin restricciones**: la forma más eficiente (normalmente para impresión 3D).
  - ↳ **Aditiva**: orientación de construcción, ángulo de voladizo máximo, espesor mínimo.
  - ↳ **Fresado 2,5 / 3 / 5 ejes**: direcciones de herramienta y diámetro mínimo de herramienta.
  - ↳ **Corte 2D**: chorro de agua, láser o plasma (formas extruidas).
  - ↳ **Fundición a presión**: dirección de desmoldeo y espesores.
- **Materiales**: lista de materiales candidatos (aluminio, acero, titanio, plásticos); cada uno da soluciones distintas.
- **Precomprobación y generar**: comprueba que todo esté definido y envía a la nube (consume créditos o requiere la extensión correspondiente).
- **Explorar (Explore)**: los resultados.
  - ↳ **Miniaturas / gráfico de dispersión**: compara soluciones por masa, coste, FS, desplazamiento, material y proceso.
  - ↳ **Filtros**: oculta lo que no cumple.
  - ↳ **Iteraciones**: ver cómo evolucionó cada solución.
  - ↳ **Comparar**: dos o más lado a lado.
- **Crear diseño desde el resultado**: convierte el resultado en geometría editable.
  - ↳ **Desde malla**: la forma tal cual.
  - ↳ **Desde contorno / BRep**: sólido con historia (en procesos 2,5 ejes y corte 2D) que puedes editar.
  - ↳ **T-Spline**: forma libre editable para afinar.
- **Volver a Inventor**: exporta STEP o usa la pestaña Fusion de Inventor para traer el diseño a tu ensamble.

El diseño generativo vive en Fusion (requiere créditos o suscripción de Simulation Extension). Tu Inventor tiene la pestaña **Fusion** (Interoperabilidad de Fusion) para enviar el modelo.

1. En Inventor, prepara un ensamble o pieza con la geometría que debe conservarse y la que es obstáculo (por ejemplo: alojamiento, caras de apoyo y un cilindro del espacio del eje). **Fusion › Enviar a Fusion** (o exporta STEP).
2. En Fusion, espacio de trabajo **Diseño generativo**: **Conservar geometría** (verde) y **Geometría de obstáculo** (roja); un **espacio inicial** opcional.
3. **Casos de carga**: crea varios (carga de trabajo, carga de montaje, peso) con restricciones y cargas propias; el resultado debe resistir todos.
4. **Objetivos**: minimizar masa con factor de seguridad objetivo, o maximizar rigidez con un límite de masa.
5. **Fabricación**: sin restricción, aditiva (ángulo de voladizo), fresado 2,5, 3 y 5 ejes (diámetro de herramienta), fundición, corte 2D (chorro de agua) y materiales a estudiar.
6. Generar. En **Explorar** filtra por masa, coste, FS, desplazamiento y método; compara resultados lado a lado.
7. **Crear diseño** (T-Spline o malla) y devuélvelo a Inventor (STEP, o desde la pestaña Fusion).
8. **Lattice**: en Fusion/Netfabb o el complemento de fabricación aditiva se rellenan zonas con estructuras reticulares para aligerar piezas impresas; Inventor tiene **Entornos › Impresión 3D** para preparar la exportación.

---

[← 12. Optimización paramétrica y de forma](13_optimizacion.md) · [🏠 Índice](../README.md) · [14. Post-procesamiento y validación de resultados →](15_post.md)
