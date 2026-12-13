# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "c9b3801d-ae89-4d26-8f95-0465d4af56cc",
# META       "default_lakehouse_name": "lh_sales_analysis",
# META       "default_lakehouse_workspace_id": "6a43979e-c040-4d21-bf6d-1eb6e779adeb",
# META       "known_lakehouses": [
# META         {
# META           "id": "c9b3801d-ae89-4d26-8f95-0465d4af56cc"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# ## Schemas de la arquitectura medallion
# Crea `bronze`, `silver` y `gold` en `lh_sales_analysis`. Es idempotente.
# Usa `lh_sales_analysis` como lakehouse por defecto.

# PARAMETERS CELL ********************

schema_names = ["bronze", "silver", "gold"]

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

for schema_name in schema_names:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {schema_name}")

spark.sql("SHOW SCHEMAS").show(truncate=False)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
