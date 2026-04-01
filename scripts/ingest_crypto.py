import duckdb
import os

def run_crypto_pipeline():
    # Usamos el nombre directo, ya que en C:\proyectos no habrá bloqueos
    db_name = 'crypto_warehouse.db'
    
    print(f"--- Intentando crear base de datos: {db_name} ---")

    try:
        # Conectar (esto creará el archivo automáticamente)
        con = duckdb.connect(db_name)
        print("--- Conectado a DuckDB exitosamente ---")

        # Crear tabla
        con.execute("""
            CREATE OR REPLACE TABLE raw_prices (
                symbol VARCHAR,
                price_usd DOUBLE,
                timestamp TIMESTAMP
            )
        """)

        # Insertar datos
        con.execute("""
            INSERT INTO raw_prices VALUES 
            ('BTC', 65000.50, '2024-03-20 10:00:00'),
            ('ETH', 3500.20, '2024-03-20 10:00:00')
        """)
        
        print("✓ Datos insertados exitosamente.")
        print(con.execute("SELECT * FROM raw_prices").df())
        con.close()
        
    except Exception as e:
        print(f"Error detectado: {e}")

if __name__ == "__main__":
    run_crypto_pipeline()