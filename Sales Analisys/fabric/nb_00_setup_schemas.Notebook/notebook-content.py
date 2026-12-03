# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "eb87824e-6172-4121-be2d-2e5c38f6bcc8",
# META       "default_lakehouse_name": "lh_sales_analysis",
# META       "default_lakehouse_workspace_id": "19bf57c1-dd8f-4c6c-8952-d6c4d46f8db4",
# META       "known_lakehouses": [
# META         {
# META           "id": "eb87824e-6172-4121-be2d-2e5c38f6bcc8"
# META         }
# META       ]
# META     },
# META     "warehouse": {
# META       "known_warehouses": []
# META     }
# META   }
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
