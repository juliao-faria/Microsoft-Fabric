# CLAUDE.md — Reglas de trabajo para Microsoft Fabric

Proyecto: Sales Analysis (ingeniería de datos end-to-end en Microsoft Fabric).
Todo el trabajo se realiza dentro de esta carpeta (`Sales Analisys/fabric/`).

## Reglas de contexto y ahorro de tokens
- **Alcance:** Edita y crea archivos únicamente dentro de `Sales Analisys/fabric/`.
- **Exploración mínima:** Nunca leas el repositorio completo de golpe. Lista solo los nombres de carpeta si necesitas ubicarte y abre únicamente los archivos indicados con `@` o estrictamente necesarios para la tarea.
- **Ignorar:** No leas ni modifiques `source/`, `docs/`, `.git/` ni archivos de datos (`.csv`, `.parquet`, logs) salvo petición explícita.

## Arquitectura y Orquestación (Medallion)
- **Capas:** `bronze` (crudo de GitHub CSV y ADLS Gen2 + metadatos de ingesta, sin transformar) -> `silver` (limpieza, validación, tipado, deduplicación, estandarización) -> `gold` (esquema en estrella: `DimProduct`, `FactSalesOrder` para Power BI). Nunca saltes capas.
- **Orquestación:** Data Factory modular (`pl_orchestrator_*` invocando pipelines hijos reutilizables y parametrizados; sin rutas ni IDs fijos).

## Código y Nomenclatura (`snake_case` minúsculas)
- **Notebooks:** PySpark/Spark SQL preferido. Una responsabilidad por notebook, parámetros en celda inicial, sin credenciales ni rutas personales. Cargas idempotentes en tablas Delta.
- **Prefijos de ítems:** `ws_<proyecto>_<entorno>` (`ws_sales_analysis_dev`), `lh_<proyecto>` (`lh_sales_analysis`), `nb_<nn>_<capa>_<acción>` (`nb_00_setup_schemas`, `nb_01_bronze_ingest_sales`), `pl_<propósito>`, `sm_<proyecto>`, `rpt_<proyecto>`.
- **Tablas y Files:** `bronze.<origen>_<entidad>`, `silver.<entidad>`, `gold.dim_*`, `gold.fact_*` (sin prefijo de capa en el nombre). Landing en `Files/landing/<origen>/<entidad>/`.

## Items de Fabric como código (Git integration)
- **Reglas generales:**
  - Ruta: `Sales Analisys/fabric/<displayName>.<Tipo>/` (carpeta y `displayName` coinciden).
  - No modificar `.platform` existentes ni inventar GUIDs (obtenerlos de Fabric o preguntar). Para ítems nuevos, generar `logicalId` nuevo con `[guid]::NewGuid()`.
  - Si Fabric reescribe un archivo al sincronizar, su versión es la referencia. Si dudas de un formato sin ejemplo en el repo, pide crear uno mínimo en el workspace como plantilla.
  - Guardar en JSON válido y UTF-8 **sin BOM** (usar PowerShell 7 o herramienta directa, evitar `-Encoding utf8` en PS 5.1).
- **Esquema `.platform`:** (`type` case-sensitive: `Lakehouse`, `Notebook`, `DataPipeline`, `SemanticModel`, `Report`)
  ```json
  {
    "\$schema": "https://microsoft.com",
    "metadata": { "type": "Notebook", "displayName": "nb_00_setup_schemas", "description": "..." },
    "config": { "version": "2.0", "logicalId": "<guid>" }
  }
  ```
- **Estructura por tipo de ítem:**
  - **Lakehouse:** `lakehouse.metadata.json`, `shortcuts.metadata.json`. (Git no guarda datos; schemas se crean en `nb_00_setup_schemas` con `CREATE SCHEMA IF NOT EXISTS`; por REST API usar `creationPayload.enableSchemas = true`).
  - **Notebook (`notebook-content.py`):** Inicia con `# Fabric notebook source` + bloque `# METADATA ********************` (`kernel_info`, `dependencies`, conservar IDs de Fabric). Celdas: `# CELL ********************`, `# PARAMETERS CELL ********************`, `# MARKDOWN ********************` (líneas con `# `). Cierre de celda con `# METADATA ********************` (`# META` con `language`, `language_group`). Magics con `# MAGIC ` (ej. `# MAGIC %%sql`).
  - **DataPipeline (`pipeline-content.json`):** `properties.activities[]` con `name`, `type`, `dependsOn` (`Succeeded`), `policy` (`timeout`, `retry` explícitos), `typeProperties`. Notebooks usan `TridentNotebook` (`notebookId`, `workspaceId`, `parameters`). Copiar estructura de hijos/conexiones desde un export real de Fabric.
  - **SemanticModel y Report:** Modelo en **TMDL** (no `model.bim`) sobre `gold` con relaciones y DAX explícitas. Reporte en **PBIR** (`definition.pbir` con `byPath`: `../sm_sales_analysis.SemanticModel`).
- **Validación y despliegue:** Antes de commit validar sintaxis JSON y `logicalId` únicos. Scripts REST van en `deploy/` (idempotentes, parametrizados, con `az login` y espera de HTTP 202). Indicar qué queda sin verificar en Fabric antes de cerrar.

## Seguridad, Git e Idioma
- **Seguridad:** Cero secretos, claves, tokens ni cadenas de conexión en el repo. Usar conexiones/identidades de Fabric o Key Vault.
- **Git:** Ejecutar `git pull` antes de editar y antes de hacer `push` a `main` (Fabric hace commits en `main`). Commits pequeños en español, solo dentro de `Sales Analisys/fabric/`, sin `--force`, sin outputs de notebooks ni borrados no pedidos.
- **Idioma:** Responde y documenta en español; nombres de código y tablas en inglés.
