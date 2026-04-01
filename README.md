# Crypto Analytics Pipeline 🚀

Un pipeline de ingeniería de datos sencillo y eficiente que procesa precios de criptomonedas.

## Stack Tecnológico
* **Python**: Ingesta y generación de datos.
* **DuckDB**: Base de datos OLAP in-process (rápida y local).
* **dbt**: (En proceso) Transformación y modelado de datos.

## Cómo ejecutar
1. Instalar dependencias: `pip install -r requirements.txt`
2. Ejecutar la ingesta: `python scripts/ingest_crypto.py`