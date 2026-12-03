# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "7c1e5a52-3b0f-4d6e-9a41-2f8d6b9c0e11",
# META       "default_lakehouse_name": "lh_sales_analysis",
# META       "default_lakehouse_workspace_id": "00000000-0000-0000-0000-000000000000",
# META       "known_lakehouses": [
# META         {
# META           "id": "7c1e5a52-3b0f-4d6e-9a41-2f8d6b9c0e11"
# META         }
# META       ]
# META     }
# META   }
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
