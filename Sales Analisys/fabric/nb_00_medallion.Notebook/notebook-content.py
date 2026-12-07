# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# MARKDOWN ********************

# # nb_00_medallion
# Crea los schemas de la arquitectura Medallion (`bronze`, `silver`, `gold`) en el Lakehouse por defecto.
# Es idempotente: se puede ejecutar varias veces sin error.
# Antes de ejecutarlo, adjunta `lh_sales_analysis` como Lakehouse por defecto.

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
