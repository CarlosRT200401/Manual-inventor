Anterior: [8. Análisis estático estructural (Análisis de tensión)](09_tension.md) | [Índice](../README.md) | Siguiente: [10. Análisis avanzados con Inventor Nastran](11_nastran.md)

<a id="malla"></a>

# 9. Mallado avanzado y validación numérica

**En este módulo:** [Control global y local de malla](#control-global-y-local-de-malla) · [Elementos lineales vs parabólicos; tetraedros, hexaedros y lámina](#elementos-lineales-vs-parabolicos-tetrae) · [Métricas de calidad de malla](#metricas-de-calidad-de-malla) · [Convergencia de malla (h-adaptativa)](#convergencia-de-malla-h-adaptativa) · [Diagnóstico y tratamiento de singularidades](#diagnostico-y-tratamiento-de-singularida)

> [!NOTE]
> **Resumen del módulo**
>
> El resultado de un FEA solo es tan bueno como su **malla**. Aprendes a controlar el tamaño de los elementos en toda la pieza y en zonas concretas, la diferencia entre elementos lineales, parabólicos, tetraedros, hexaedros y láminas, cómo juzgar la calidad de una malla, cómo hacer un estudio de **convergencia** (refinar hasta que el resultado deje de cambiar) y cómo reconocer y tratar **singularidades**, el error más común en FEA: tensiones "infinitas" que no existen.

<a id="control-global-y-local-de-malla"></a>

## Control global y local de malla

#### Configuración de malla: cada campo

- **Tamaño medio de elemento**: fracción de la diagonal de la caja que envuelve el modelo. 0,1 por defecto; 0,05 da el doble de detalle (y unas 8 veces más elementos).
- **Tamaño mínimo de elemento**: fracción del tamaño medio; permite elementos más pequeños en detalles finos.
- **Factor de modificación**: cuánto puede crecer un elemento respecto a su vecino (1,5 por defecto). Más bajo = transiciones más suaves.
- **Ángulo máximo de giro**: cuántos grados de arco cubre un elemento en una cara curva (60° por defecto; baja a 30° en agujeros y empalmes).
- **Crear elementos de malla curva**: los elementos siguen la curvatura de la geometría. Déjalo activado salvo errores de malla.
- **Usar medida basada en pieza para malla de ensamble**: cada pieza malla según su propio tamaño (piezas pequeñas no quedan con elementos gigantes).
- **Control de malla local**: tamaño absoluto en mm para caras o aristas seleccionadas.

1. **Análisis › Configuración de malla**: **tamaño medio** (fracción de la caja envolvente: 0,1 por defecto; baja a 0,05 para más detalle), **tamaño mínimo** (fracción del medio), **factor de modificación** (transición entre zonas) y **ángulo máximo de giro** (elementos en curvas).
2. **Crear elementos de malla curva**: elementos parabólicos que siguen la geometría (déjalo activo).
3. **Control de malla local**: selecciona caras o aristas críticas (el empalme del alojamiento) y un tamaño de elemento menor.
4. **Vista de malla** para verla antes de simular.

![Configuración de malla](../img/09_07_config_malla.jpg)

*Configuración de malla.*

![Control local](../img/09_08_control_local_malla.jpg)

*Control de malla local.*

<a id="elementos-lineales-vs-parabolicos-tetrae"></a>

## Elementos lineales vs parabólicos; tetraedros, hexaedros y lámina

- **Tetraedro lineal** (4 nodos): rígido en exceso, necesita mallas muy finas. **Parabólico** (10 nodos): captura flexión con menos elementos; es el que usa Inventor.
- **Hexaedros**: más eficientes en geometrías extruidas; Inventor Stress Analysis no los genera (Nastran sí con barrido).
- **Lámina (Shell)**: para piezas delgadas vía superficie media; uno o dos elementos a través del espesor en sólidos sería impreciso.

<a id="metricas-de-calidad-de-malla"></a>

## Métricas de calidad de malla

- **Relación de aspecto**: lado mayor/lado menor; ideal < 5, revisar > 10.
- **Oblicuidad (skewness)**: desviación del elemento ideal; < 0,75 aceptable.
- **Jacobiano**: distorsión de elementos curvos; debe ser positivo y cercano a 1. Inventor Stress Analysis no muestra estas métricas; Nastran sí (*Calidad de malla*).

<a id="convergencia-de-malla-h-adaptativa"></a>

## Convergencia de malla (h-adaptativa)

#### Configuración de convergencia: cada campo

- **Número máximo de refinamientos h**: cuántas veces vuelve a mallar más fino donde hace falta (0 = sin convergencia; 2 a 4 típico).
- **Criterio de detención (%)**: si el resultado cambia menos de este porcentaje entre dos refinamientos, para.
- **Umbral de refinamiento h (0 a 1)**: qué porcentaje de elementos con mayor error se refinan.
- **Resultados a converger**: Von Mises o primera/tercera principal, o desplazamiento.
- **Geometría**: incluir o excluir caras del refinamiento (excluye aristas vivas que nunca convergerán).

1. **Análisis › Configuración de convergencia**: número máximo de refinamientos h (por ejemplo 3), criterio de parada (% de cambio, típico 10% o 5%), umbral de refinamiento y resultados a vigilar (von Mises o desplazamiento).
2. Marca geometría a excluir del refinamiento (aristas vivas que nunca convergerán).
3. Simular y abrir **Gráfico de convergencia**: la curva debe aplanarse. Si sube sin parar, hay una singularidad.

![Convergencia](../img/09_09_config_convergencia.jpg)

*Configuración de convergencia.*

<a id="diagnostico-y-tratamiento-de-singularida"></a>

## Diagnóstico y tratamiento de singularidades

- **Qué es**: punto donde la tensión teórica es infinita (esquina viva interior, carga puntual, borde de una restricción fija). Al refinar la malla, la tensión crece sin límite.
- **Cómo detectarla**: máximo en una arista viva o en el borde de la restricción, y gráfico de convergencia que no se estabiliza.
- **Qué hacer**: modela el empalme real; aplica cargas sobre áreas (no puntos); sustituye fijas por restricciones más realistas (pasador, sin fricción, contacto); o lee la tensión a una distancia de la singularidad (sonda) y justifica que es local.

---

Anterior: [8. Análisis estático estructural (Análisis de tensión)](09_tension.md) | [Índice](../README.md) | Siguiente: [10. Análisis avanzados con Inventor Nastran](11_nastran.md)
