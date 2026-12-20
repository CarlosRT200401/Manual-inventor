Anterior: [10. Análisis avanzados con Inventor Nastran](11_nastran.md) | [Índice](../README.md) | Siguiente: [12. Optimización paramétrica y de forma](13_optimizacion.md)

<a id="dinamica"></a>

# 11. Simulación dinámica y acoplamiento de cargas `probado`

> [!NOTE]
> **Resumen del módulo**
>
> La **Simulación dinámica** convierte el ensamble en un mecanismo real: con masas, inercias, motores, muelles, fricción y gravedad. Responde preguntas como "¿qué par necesita el motor para arrancar?", "¿qué fuerza soporta este rodamiento en el pico?" o "¿a qué velocidad golpea esta pieza?". Aprendes a convertir uniones en juntas, a imponer movimientos con perfiles de velocidad (**Input Grapher**), a leer fuerzas y velocidades en el tiempo (**Output Grapher**) y a **exportar esas cargas al análisis de tensión**, de modo que el cálculo de movimiento alimenta el de resistencia.

#### Simulación dinámica: cinta y navegador

- **Juntas (Joints)**: cómo se mueven las piezas entre sí.
  - **Convertir restricciones automáticamente**: transforma uniones y restricciones de ensamble en juntas.
  - **Insertar junta**: manual.
    - *Juntas estándar*: revolución, prismática, cilíndrica, esférica, plana, punto-línea, soldada (rígida).
    - *Juntas de rodadura*: engranajes, cremallera, polea-correa, leva-seguidor con relación de transmisión.
    - *Juntas deslizantes*: superficie sobre superficie con contacto continuo.
    - *Juntas 2D de contacto*: contacto entre curvas en un plano (levas, trinquetes) con rigidez y restitución.
    - *Contacto 3D*: choques entre sólidos (lento; solo donde haga falta).
    - *Juntas de fuerza*: muelle, amortiguador, gato (actuador lineal) con rigidez y longitud libre.
  - **Editar junta (por grado de libertad)**: pestañas dentro de la junta.
    - *Movimiento impuesto*: posición, velocidad o aceleración, constante o por tabla del Input Grapher.
    - *Condición inicial*: posición o velocidad al empezar.
    - *Muelle / amortiguamiento / fricción*: en la propia junta.
- **Cargas**: fuerza y par externos, constantes o función del tiempo; gravedad (por defecto −Y; cambia la dirección).
- **Input Grapher**: editor gráfico de leyes de movimiento: puntos, rampas, curvas cúbicas, ecuaciones; una ley de arranque suave evita picos de par falsos.
- **Reproductor de simulación**: tiempo final, número de imágenes, ejecutar, ver en tiempo real o calcular primero.
- **Output Grapher**: gráficos y tablas de resultados.
  - **Variables por junta**: posición, velocidad, aceleración, fuerza y par de reacción, par impulsor.
  - **Trazar trayectoria**: curva que sigue un punto (trayectoria de un brazo).
  - **Exportar a Excel**: datos numéricos.
  - **Exportar a FEA**: seleccionas instantes y la pieza; las cargas aparecen en Análisis de tensión.
- **Configuración de simulación**: precisión, modo de cálculo, gravedad, unidades.
- **Publicar película**: vídeo AVI o WMV del movimiento.
- **Excluir de la simulación**: piezas que no influyen (tornillos) para acelerar.

1. Activa el complemento si hace falta (**Herramientas › Complementos › Simulación: simulación dinámica**) y entra en **Entornos › Simulación dinámica**.
2. **Convertir restricciones** a juntas estándar: Inventor transforma uniones y restricciones (la unión rotacional del eje se vuelve *Junta de revolución*). Las piezas fijas quedan en el grupo *Fijo*.
3. Edita cada junta: pestaña de grado de libertad con **movimiento impuesto** (velocidad o posición constante o por tabla), **fricción**, **amortiguamiento** y **resorte** (rigidez y longitud libre). También juntas de contacto 2D/3D y de resorte/amortiguador/gato.
4. **Fuerzas y torques externos**: Cargar › Fuerza / Par; magnitud constante o en función del tiempo.
5. **Input Grapher** (clic en el lápiz del valor): dibuja el perfil de velocidad (rampa de arranque 0 a 1 500 rpm en 0,5 s, meseta, frenado) con puntos y curvas.
6. **Simular**: tiempo final e imágenes; el reproductor muestra el movimiento.
7. **Output Grapher**: elige variables (fuerza de reacción en la junta, par impulsor, velocidad, aceleración) y represéntalas en el tiempo; exporta a Excel.
8. **Exportar a FEA**: en el Output Grapher selecciona instantes (por ejemplo el pico de reacción), luego **Exportar a FEA** y elige la pieza: en Análisis de tensión aparecen esas cargas para el estudio de movimiento.

![Simulación dinámica](../img/12_01_entorno_simulacion_dinamica.jpg)

*Entorno de Simulación dinámica con el reproductor.*

![Output grapher](../img/12_02_output_grapher.jpg)

*Output Grapher.*

---

Anterior: [10. Análisis avanzados con Inventor Nastran](11_nastran.md) | [Índice](../README.md) | Siguiente: [12. Optimización paramétrica y de forma](13_optimizacion.md)
