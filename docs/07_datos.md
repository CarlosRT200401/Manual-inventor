Anterior: [5. Documentación técnica 2D y manufactura](06_dibujo.md) | [Índice](../README.md) | Siguiente: [7. Fundamentos y preparación de la geometría para FEA](08_fea-fund.md)

<a id="datos"></a>

# 6. Gestión de datos y colaboración

**En este módulo:** [Resolución de vínculos rotos y migración de versiones](#g-vinculos) · [Control de revisiones, ciclos de vida y check-in / check-out en Vault `no instalado`](#g-vault)

La configuración del .ipj está en [Preparación](01_preparacion.md#p-ipj). Aquí, cómo reparar y versionar.

> [!NOTE]
> **Resumen del módulo**
>
> Cuando un proyecto crece aparecen problemas que no son de modelado: piezas que "no se encuentran", archivos copiados que apuntan al original, varias personas editando lo mismo, versiones que se pierden. Aquí aprendes a **reparar vínculos rotos**, a renombrar y copiar diseños sin romperlos con **Design Assistant** y **Pack and Go**, a migrar archivos a una versión nueva y los conceptos de **Vault**: proteger y desproteger archivos (check-in / check-out) para que dos personas no editen lo mismo, revisiones, estados de ciclo de vida y aprobación.

<a id="g-vinculos"></a>

## Resolución de vínculos rotos y migración de versiones

#### Herramientas de gestión de archivos

- **Resolver vínculo (Resolve Link)**: al abrir un ensamble con piezas no encontradas, Inventor pregunta: busca el archivo, salta o sustituye. Con "Usar ruta en sesión" corrige todos los iguales.
- **Design Assistant**: clic derecho en un archivo en el Explorador de Windows > Design Assistant.
  - **Gestionar**: renombra, copia o sustituye archivos y actualiza todas las referencias de los ensambles y planos.
  - **Propiedades**: edita iProperties de muchos archivos a la vez.
  - **Dónde se usa**: qué ensambles y planos usan una pieza.
- **Pack and Go**: clic derecho en el ensamble > Pack and Go: copia el ensamble con todo lo que necesita (piezas, planos, Centro de contenido) a una carpeta nueva y crea un proyecto propio. Ideal para enviar a un cliente o archivar.
- **Copiar diseño (Copy Design)**: en Vault, duplica un diseño completo con nombres nuevos.
- **Programador de tareas**: migrar (abrir y guardar en la versión nueva), actualizar estilos, imprimir lotes.
- **Comprobar compatibilidad**: Inventor abre archivos de versiones anteriores pero no al revés; para enviar a versiones antiguas usa STEP o Inventor Lite viewer.

1. Al abrir un ensamble con archivos movidos aparece **Resolver vínculo**: navega al archivo correcto; marca *Usar la misma ruta para todos* y *Omitir todos los no resueltos* si faltan muchos. Comprueba primero que el proyecto activo es el correcto.
2. Para mover o renombrar sin romper nada usa **Design Assistant** (Inicio de Windows › Autodesk Inventor › Design Assistant, o clic derecho en el archivo › Design Assistant): abre el ensamble, columna *Acción* › Cambiar nombre/Copiar y guarda; actualiza todas las referencias.
3. **Pack and Go** (clic derecho sobre el .iam en el Explorador › Pack and Go): copia un ensamble con todas sus referencias a otra carpeta y crea un .ipj nuevo.
4. **Migración**: los archivos de versiones antiguas se abren y se migran al guardar (no se pueden abrir luego en la versión vieja). Migra en lote con **Herramientas › Migración de tareas** (Task Scheduler): Migrar archivos, Actualizar diseño, Imprimir y Exportar.
5. Para dar archivos a alguien con versión anterior: exporta STEP, o el cliente instala Inventor View / usa Autodesk Viewer.

<a id="g-vault"></a>

## Control de revisiones, ciclos de vida y check-in / check-out en Vault `no instalado`

#### Vault: conceptos y comandos

- **Bóveda (Vault)**: base de datos en un servidor con todos los archivos y su historial.
- **Obtener / Desproteger (Check Out)**: bajas el archivo y lo bloqueas para que nadie más lo edite.
- **Proteger (Check In)**: subes los cambios con un comentario; se crea una versión nueva.
- **Versión**: cada guardado protegido (automático).
- **Revisión**: hito oficial (A, B, C) al liberar.
- **Estados de ciclo de vida**: En trabajo > En revisión > Liberado > Obsoleto. Liberado no se puede editar.
- **Órdenes de cambio (Vault Professional)**: flujo de aprobación con firmas.
- **Búsqueda y "Dónde se usa"**: encontrar archivos por propiedades.
- **Copia de diseño (Copy Design)**: duplicar proyectos con nombres nuevos.

En esta instalación no aparece el complemento de Vault; el flujo estándar es:

1. Instala Vault Client y el complemento para Inventor. Crea un proyecto tipo **Vault** (.ipj) apuntando a la carpeta de trabajo y al almacén.
2. Inicia sesión: pestaña **Vault** en Inventor.
3. **Check-in** (proteger): sube el archivo y sus dependencias; queda una versión nueva. **Check-out** (desproteger): reservas el archivo para editarlo; nadie más puede guardarlo. **Deshacer check-out** descarta cambios.
4. **Obtener revisión**: descarga la última versión de lo que otros cambiaron.
5. **Estados del ciclo de vida** (Vault Professional): Trabajo en curso › En revisión › Publicado › Obsoleto. Al publicar sube la **revisión** (A, B, C) y se bloquea la edición.
6. **Órdenes de cambio (ECO)**, **Copiar diseño** y búsquedas por iProperties completan la gestión.

> [!TIP]
> **Sin Vault**
>
> Al menos: un proyecto por producto, el campo *Revisión* en iProperties y en el cajetín, y una tabla de revisiones en el plano (**Anotar › Tabla de revisión**).

---

Anterior: [5. Documentación técnica 2D y manufactura](06_dibujo.md) | [Índice](../README.md) | Siguiente: [7. Fundamentos y preparación de la geometría para FEA](08_fea-fund.md)
