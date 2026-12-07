# CLAUDE.md — Reglas de trabajo para Microsoft Fabric

Proyecto: Sales Analysis (ingeniería de datos end-to-end en Microsoft Fabric).
Todo el trabajo se realiza dentro de esta carpeta (`Sales Analisys/fabric/`).

## Alcance
- Edita y crea archivos únicamente dentro de `Sales Analisys/fabric/`.
- No modifiques `source/` (datos de origen) ni `docs/` salvo petición explícita.

## Arquitectura (Medallion)
- **Bronze**: datos crudos tal como llegan del origen (GitHub CSV y ADLS Gen2). Sin transformaciones; solo añadir metadatos de ingesta (fecha de carga, archivo de origen).
- **Silver**: limpieza, validación, tipado, deduplicación y estandarización.
- **Gold**: modelos listos para negocio (esquema en estrella: `DimProduct`, `FactSalesOrder`) que alimentan el modelo semántico de Power BI.
- Cada capa lee solo de la capa anterior; nunca saltes capas.

## Orquestación
- Data Factory: un pipeline padre que invoca pipelines/actividades hijas reutilizables.
- Mantén los pipelines modulares y parametrizados; evita valores fijos (rutas, nombres de tablas) dentro de las actividades.

## Código
- Transformaciones en PySpark, Python o SQL. Prefiere PySpark/Spark SQL para volúmenes grandes.
- Notebooks: una responsabilidad por notebook, con parámetros en una celda inicial, sin credenciales ni rutas personales.
- Escribe tablas Delta. La capa la da el schema (`bronze.`, `silver.`, `gold.`), por lo que las tablas NO llevan prefijo de capa; en gold usa `dim_` y `fact_`.

## Convención de nombres
- Todo en `snake_case` minúsculas con prefijo de tipo: `ws_`, `lh_`, `nb_`, `pl_`, `sm_`, `rpt_`.
- Workspace `ws_<proyecto>_<entorno>` (`ws_sales_analysis_dev`); Lakehouse `lh_<proyecto>` (`lh_sales_analysis`).
- Notebooks `nb_<nn>_<capa>_<acción>` (`nn` = orden de ejecución, p. ej. `nb_00_setup_schemas`, `nb_01_bronze_ingest_sales`); pipelines `pl_<propósito>` (padre `pl_orchestrator_*`).
- Tablas: `bronze.<origen>_<entidad>`, `silver.<entidad>`, `gold.fact_*` / `gold.dim_*`. Columnas en `snake_case`.
- Files: `Files/landing/<origen>/<entidad>/`.
- Las cargas deben ser idempotentes (re-ejecutar no duplica datos).

## Items de Fabric como código (Git integration)

### Reglas generales
- Cada item vive en `Sales Analisys/fabric/<displayName>.<Tipo>/`; carpeta y `displayName` coinciden.
- No modificar los `.platform` existentes. Un item nuevo (o copiado) lleva un `logicalId` nuevo, generado con `[guid]::NewGuid()`, y su propio `displayName`.
- `logicalId` (en Git) no es el id del item en el workspace; no usar uno en lugar del otro.
- No inventar GUIDs de workspace, item o conexión: obtenerlos de Fabric (API o archivos ya sincronizados) o preguntar.
- Si Fabric reescribe un archivo al sincronizar, su versión es la referencia de formato.
- Si dudas de un formato, consulta la documentación de Microsoft Learn o pregunta; no lo inventes. Para un tipo de item sin ejemplo en el repo, pedir que se cree uno mínimo en el workspace y se haga commit desde Fabric, y usarlo como plantilla.
- JSON válido y UTF-8 sin BOM (en PowerShell 5.1, `-Encoding utf8` añade BOM; usar la herramienta de escritura o PowerShell 7).

### `.platform`
```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
  "metadata": { "type": "Notebook", "displayName": "nb_00_setup_schemas", "description": "..." },
  "config": { "version": "2.0", "logicalId": "<guid>" }
}
```
`type` distingue mayúsculas: `Lakehouse`, `Notebook`, `DataPipeline`, `SemanticModel`, `Report`.

### Archivos por tipo
| Tipo | Archivos además de `.platform` |
|---|---|
| Lakehouse | `lakehouse.metadata.json`, `shortcuts.metadata.json` |
| Notebook | `notebook-content.py` |
| DataPipeline | `pipeline-content.json` |
| SemanticModel | `definition.pbism`, `definition/` (TMDL) |
| Report | `definition.pbir`, `definition/` (PBIR) |

### Lakehouse
- Git guarda solo la definición, no las tablas ni los archivos. Los schemas se crean con `nb_00_setup_schemas` (`CREATE SCHEMA IF NOT EXISTS`).
- Al crearlo por REST API, habilitar schemas con `creationPayload.enableSchemas = true`.

### Notebook (`notebook-content.py`)
- Primera línea `# Fabric notebook source`, seguida del bloque `# METADATA ********************` del notebook (`kernel_info`, `dependencies`).
- Celdas: `# CELL ********************`, `# MARKDOWN ********************` (cada línea con `# `) o `# PARAMETERS CELL ********************` para parámetros.
- Cada celda de código termina con su bloque `# METADATA ********************` (líneas `# META`) con `language` y `language_group`.
- Magics en archivos `.py`: prefijar cada línea con `# MAGIC ` (p. ej. `# MAGIC %%sql`).
- En un notebook nuevo no escribir a mano ids de lakehouse o workspace en `dependencies`; conservar los que haya escrito Fabric.

### DataPipeline (`pipeline-content.json`)
- Estructura: `properties.activities[]` con `name`, `type`, `dependsOn`, `policy`, `typeProperties`.
- Notebook: actividad `TridentNotebook` con `notebookId`, `workspaceId` y `parameters`.
- Para invocar pipelines hijos y para las conexiones, copiar la forma de un pipeline exportado por Fabric.
- Definir `timeout` y `retry` explícitos y encadenar con `dependsOn` (`Succeeded`).

### SemanticModel y Report
- Modelo en TMDL (no `model.bim`) sobre las tablas `gold`, con relaciones y medidas DAX explícitas.
- Reporte en PBIR; `definition.pbir` referencia el modelo por ruta relativa (`byPath`: `../sm_sales_analysis.SemanticModel`).

### Validación y despliegue
- Antes de commit: validar que los JSON parsean y que no hay `logicalId` repetidos.
- Despliegue preferido: Git integration (carpeta `Sales Analisys/fabric`). Los scripts REST van en `deploy/`: idempotentes, parametrizados por workspace, con token de `az login` y esperando las operaciones largas (HTTP 202).
- No dar un item por funcional sin haberlo sincronizado o ejecutado en Fabric; indicar qué queda sin verificar.

## Seguridad
- Nunca incluyas secretos, claves, tokens ni cadenas de conexión en el repositorio.
- Usa conexiones/identidades gestionadas de Fabric o Key Vault.

## Git
- Commits pequeños y descriptivos, en español, con una sola idea cada uno.
- Antes de commit: revisa `git status` y `git diff`; solo añade archivos de `Sales Analisys/fabric/`.
- Haz push a `main` solo tras el commit; nunca uses `--force`.
- Fabric también hace commits en `main`: ejecutar `git pull` antes de editar y antes del push.
- No incluir borrados de items en un commit sin que se hayan pedido.
- No subas archivos de datos grandes ni salidas de ejecución de notebooks.

## Idioma
- Responde y documenta en español; nombres de código y tablas en inglés.
