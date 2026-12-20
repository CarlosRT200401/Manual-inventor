Anterior: [15. Tecnologías nuevas y hacia dónde va el diseño mecánico](16_nuevas.md) | [Índice](../README.md)

<a id="anexos"></a>

# Anexos

**En este módulo:** [Errores reales encontrados al construir el proyecto (y cómo evitarlos)](#x-lecciones) · [Atajos por defecto y glosario español / inglés](#x-atajos)

<a id="x-lecciones"></a>

## Errores reales encontrados al construir el proyecto (y cómo evitarlos)

| Síntoma | Causa | Solución |
|---|---|---|
| "No se puede crear el parámetro" | Nombre igual a una unidad: A, dag, Lb, Wb | Nombres largos o con guion bajo |
| Excel vinculado sin parámetros | Columna C con texto que no es unidad | A nombre, B valor, C unidad, D comentario; celda inicial correcta |
| Cotas en cm o pulgadas | Plantillas por defecto de la instalación | Unidades del documento y norma ISO; corregir plantillas |
| Aviso de restricciones conflictivas | Coincidencia y nivelación incompatibles en los mismos planos | Usar solo nivelaciones con desfase |
| Vaciado en multicuerpo falla | El vaciado afecta a un cuerpo por operación | Una operación por cuerpo, o vaciar antes de dividir |
| Exportación PDF/STEP falla por código | Traductores descargados | Activar en Herramientas › Complementos |
| Agujero en estado "controlador perdido" | Dirección hacia fuera del material | Invertir dirección (flecha) |
| Inventor se cerró al cancelar Barrido/Pestaña con Esc durante automatizaciones | Paneles de propiedades interrumpidos externamente | Guardar con frecuencia (Ctrl+S) y cerrar paneles con Cancelar |

<a id="x-atajos"></a>

## Atajos por defecto y glosario español / inglés

Los atajos se personalizan en **Herramientas › Personalizar › Teclado**.

| Tecla | Comando | Tecla | Comando |
|---|---|---|---|
| S | Iniciar boceto 2D | F2 / F3 / F4 | Encuadre / Zoom / Órbita |
| E | Extrusión | F5 | Vista anterior |
| R | Revolución | F6 | Vista inicial (isométrica) |
| H | Agujero | F7 | Cortar gráficos (ver dentro en boceto) |
| L / C / D | Línea / Círculo / Cota | F8 / F9 | Mostrar / ocultar restricciones |
| P / C (ensamble) | Insertar / Restringir | Ctrl+S | Guardar |

| Español (tu Inventor) | Inglés (tutoriales) | Español | Inglés |
|---|---|---|---|
| Extrusión | Extrude | Solevación | Loft |
| Barrido | Sweep | Parche de contorno | Boundary Patch |
| Coser | Stitch | Esculpir | Sculpt |
| Empalme | Fillet | Vaciado | Shell |
| Estados del modelo | Model States | Derivar | Derive |
| Crear componentes | Make Components | Forma libre | Freeform |
| Pestaña / Pestaña solevada | Flange / Lofted Flange | Desarrollo | Flat Pattern |
| Alivio de esquina | Corner Relief | Insertar estructura | Insert Frame |
| Unión | Joint | Restringir / Coincidencia / Nivelación | Constrain / Mate / Flush |
| Conducir | Drive | Lista de piezas / Globo | Parts List / Balloon |
| Identificador de referencia | Datum Identifier | Marco de control de operación | Feature Control Frame |
| Análisis de tensión | Stress Analysis | Generador de forma | Shape Generator |

---

Anterior: [15. Tecnologías nuevas y hacia dónde va el diseño mecánico](16_nuevas.md) | [Índice](../README.md)
