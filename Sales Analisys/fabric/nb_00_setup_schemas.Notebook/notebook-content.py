# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "c9412f79-dcb1-44fd-a56c-99886334acc4",
# META       "default_lakehouse_name": "lh_sales_analysis",
# META       "default_lakehouse_workspace_id": "6a43979e-c040-4d21-bf6d-1eb6e779adeb",
# META       "known_lakehouses": [
# META         {
# META           "id": "c9412f79-dcb1-44fd-a56c-99886334acc4"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# # Creación de los schemas Medallion
# Requiere `lh_sales_analysis` como lakehouse por defecto. Se puede re-ejecutar sin efectos.

# PARAMETERS CELL ********************

schemas = "bronze,silver,gold"

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

for schema in schemas.split(","):
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {schema.strip()}")

display(spark.sql("SHOW SCHEMAS"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
