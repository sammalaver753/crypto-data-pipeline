import duckdb
# Conéctate a la base de datos
con = duckdb.connect('C:/proyectos/python_proyectos/crypto_warehouse.db')

print("--- Datos Transformados (Capa de dbt) ---")
df = con.execute("SELECT * FROM precios_limpios").df()
print(df)
con.close()