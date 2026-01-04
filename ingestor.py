# importar librerías

from pathlib import Path
import shutil

# Definir rutas de directorios
BASE_DIR = Path.cwd()

LANDING_DIR = BASE_DIR / "landing"
BRONZE_DIR = BASE_DIR / "bronze"
BAD_DATA_DIR = BASE_DIR / "bad_data"

#función principal de ingesta
def ingest_files():
    """
    Escanea la carpeta landing y mueve archivos según su validez:
    - >0 bytes  -> bronze
    - 0 bytes   -> bad_data
    """
    for file_path in LANDING_DIR.iterdir():
        try:
            # Saltar si no es archivo
            if not file_path.is_file():
                continue

            file_size = file_path.stat().st_size

            if file_size > 0:
                destination = BRONZE_DIR / file_path.name
                shutil.move(str(file_path), destination)
                print(f"Procesado: {file_path.name} -> Bronze")

            else:
                destination = BAD_DATA_DIR / file_path.name
                shutil.move(str(file_path), destination)
                print(f"Rechazado: {file_path.name} -> Bad Data")

        except Exception as e:
            # Robustez: no detener el proceso
            print(f"Error procesando {file_path.name}: {e}")

# Ejecutar ingesta 

if __name__ == "__main__":
    ingest_files()
    print("Ingesta finalizada. Carpeta landing vacía.")
