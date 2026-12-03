# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# MARKDOWN ********************

# # nb_setup_create_schemas
# Crea los schemas de la arquitectura Medallion en el Lakehouse por defecto (`lh_sales_analysis`).
# Es idempotente: se puede ejecutar varias veces sin error.
# Requiere que `lh_sales_analysis` esté adjunto como Lakehouse por defecto (lo hace `deploy/run_setup_notebook.ps1`).

# CELL ********************

schemas = ["bronze", "silver", "gold"]

for schema in schemas:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {schema}")

display(spark.sql("SHOW SCHEMAS"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
