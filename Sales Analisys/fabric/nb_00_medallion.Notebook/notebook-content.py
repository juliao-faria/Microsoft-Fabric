# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "0667d51b-b8a1-4207-83bf-5921c6a8c7fb",
# META       "default_lakehouse_name": "lh_sales_analysis",
# META       "default_lakehouse_workspace_id": "f13ba0c0-bcbe-44d8-98bb-a2b72fe6cd35",
# META       "known_lakehouses": [
# META         {
# META           "id": "0667d51b-b8a1-4207-83bf-5921c6a8c7fb"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# # nb_00_medallion
# Crea los schemas de la arquitectura Medallion (`bronze`, `silver`, `gold`) en el Lakehouse por defecto.
# Es idempotente: se puede ejecutar varias veces sin error.
# Usa `lh_sales_analysis` como Lakehouse por defecto.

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
