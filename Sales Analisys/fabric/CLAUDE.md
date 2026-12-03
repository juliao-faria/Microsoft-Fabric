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
- Escribe tablas Delta; usa nombres en `snake_case` y prefijos de capa (`bronze_`, `silver_`, `gold_`).
- Las cargas deben ser idempotentes (re-ejecutar no duplica datos).

## Seguridad
- Nunca incluyas secretos, claves, tokens ni cadenas de conexión en el repositorio.
- Usa conexiones/identidades gestionadas de Fabric o Key Vault.

## Git
- Commits pequeños y descriptivos, en español, con una sola idea cada uno.
- Antes de commit: revisa `git status` y `git diff`; solo añade archivos de `Sales Analisys/fabric/`.
- Haz push a `main` solo tras el commit; nunca uses `--force`.
- No subas archivos de datos grandes ni salidas de ejecución de notebooks.

## Idioma
- Responde y documenta en español; nombres de código y tablas en inglés.
