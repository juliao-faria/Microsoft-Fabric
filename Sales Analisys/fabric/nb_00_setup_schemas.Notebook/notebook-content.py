# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# MARKDOWN ********************

# # nb_00_setup_schemas
# Crea los schemas de la arquitectura Medallion en el Lakehouse por defecto (`lh_sales_analysis`).
# Es idempotente: se puede ejecutar varias veces sin error.
# PASO MANUAL: antes de ejecutarlo, adjunta `lh_sales_analysis` como Lakehouse por defecto (pin en el Explorer).

# CELL ********************

# MAGIC %%sql
# MAGIC CREATE SCHEMA IF NOT EXISTS bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS gold;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
