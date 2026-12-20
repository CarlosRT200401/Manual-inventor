[← 13. Diseño generativo y estructuras avanzadas (Inventor → Fusion)](14_generativo.md) · [🏠 Índice](../README.md) · [15. Tecnologías nuevas y hacia dónde va el diseño mecánico →](16_nuevas.md)

<a id="post"></a>

# 14. Post-procesamiento y validación de resultados

**En este módulo:** [Criterios de falla](#criterios-de-falla) · [Lo que hay que mirar, en orden](#lo-que-hay-que-mirar-en-orden) · [Informe técnico automático](#informe-tecnico-automatico) · [Verificación analítica manual de la base](#verificacion-analitica-manual-de-la-base)

> [!NOTE]
> **Qué vas a poder hacer con este tema**
>
> Calcular es fácil; **creerse el resultado** es lo difícil. Este módulo es el control de calidad de todo lo anterior: qué criterio de falla usar según el material, en qué orden revisar los resultados para descubrir errores, cómo generar el **informe técnico** y cómo comprobar con una **cuenta a mano** que el orden de magnitud es correcto. Un FEA sin verificación es una ilustración bonita, no una prueba de ingeniería.

<a id="criterios-de-falla"></a>

## Criterios de falla

- **Von Mises**: materiales dúctiles (aceros, aluminio). Falla si σ_vm ≥ σ_y.
- **Tresca** (cortante máximo): más conservador que von Mises (~15%).
- **Mohr-Coulomb** y **tensión principal máxima**: materiales frágiles (fundición gris, cerámicas). Usa la **1ª principal** para tracción y la **3ª principal** para compresión.

<a id="lo-que-hay-que-mirar-en-orden"></a>

## Lo que hay que mirar, en orden

#### 🌳 Lista de comprobación antes de dar por bueno un FEA

- **Unidades**: ¿N y mm?, ¿MPa?, ¿la carga es 3 000 N y no 3 000 kN?
- **Material**: ¿tiene E, Poisson, densidad y límite elástico reales? ¿Es el del estado de fabricación?
- **Restricciones**: ¿la deformada se mueve como imaginabas? ¿Hay zonas que deberían moverse y no lo hacen?
- **Cargas**: ¿la suma de reacciones coincide con la suma de cargas? ¿Dirección y cara correctas?
- **Malla**: ¿2 o 3 elementos en los espesores? ¿convergencia por debajo del 10%?
- **Singularidades**: ¿el máximo está en una arista viva, en el borde de una restricción o en el punto de una carga puntual? Entonces no es el valor real.
- **Contactos**: ¿hay piezas que se atraviesan? ¿la presión de contacto es razonable?
- **Hipótesis lineal**: ¿la tensión máxima es menor que el límite elástico y el desplazamiento pequeño frente al tamaño de la pieza? Si no, hace falta un análisis no lineal.
- **Cálculo a mano**: ¿el mismo orden de magnitud que un cálculo simplificado de vigas o placas?
- **Factor de seguridad**: ¿supera el objetivo con cargas mayoradas y en el caso más desfavorable?

1. **Desplazamiento** (con escala de deformación real o ajustada): ¿se mueve como esperabas? Si no, las restricciones están mal.
2. **Fuerzas de reacción** (Informe o sonda en restricciones): deben equilibrar las cargas aplicadas.
3. **Von Mises** y principales: localiza el máximo, revisa si es singularidad.
4. **Factor de seguridad** (estático: fluencia / tensión; dinámico: con cargas exportadas de la simulación dinámica; pandeo: factor de carga crítica de Nastran). Objetivo habitual > 2 en máquinas.
5. **Deformación equivalente** (elástica; plástica solo en no lineal) y **presión de contacto** en ensambles.
6. **Sonda** para leer valores en puntos concretos y **Animar** para entender la deformada.

![Simular](../img/09_21_dialogo_simular.jpg)

*Diálogo Simular: muestra advertencias previas (en este caso falta de cargas) antes de lanzar el cálculo.*

<a id="informe-tecnico-automatico"></a>

## Informe técnico automático

1. **Análisis › Informe**: elige estudios, formato (HTML, DOCX, MHT), tamaño de imagen y secciones (resumen, materiales, cargas, malla, resultados).
2. Añade logotipo y textos en las propiedades del informe y guarda en la carpeta del proyecto.

<a id="verificacion-analitica-manual-de-la-base"></a>

## Verificación analítica manual de la base

Antes de confiar en colores, comprueba el orden de magnitud a mano:

| Caso | Cálculo | Resultado |
|---|---|---|
| Compresión axial del alojamiento, F = 5 000 N | A = π/4·(70² − 35²) = 2 886 mm²; σ = F/A | 1,7 MPa |
| Flexión lateral del alojamiento, F = 2 000 N a 55 mm | M = 110 000 N·mm; I = π/64·(70⁴ − 35⁴) = 1,105·10⁶ mm⁴; σ = M·35/I | 3,5 MPa |
| Factor de seguridad con acero S235 | 235 / 3,5 | ≈ 67 (sobredimensionado: candidato al Generador de forma) |

Si el FEA da un orden de magnitud distinto (por ejemplo 35 MPa en lugar de 3,5), revisa unidades, dirección de la carga o una singularidad en la restricción.

---

[← 13. Diseño generativo y estructuras avanzadas (Inventor → Fusion)](14_generativo.md) · [🏠 Índice](../README.md) · [15. Tecnologías nuevas y hacia dónde va el diseño mecánico →](16_nuevas.md)
