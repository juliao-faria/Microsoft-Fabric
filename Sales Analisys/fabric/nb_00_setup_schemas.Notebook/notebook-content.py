# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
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
