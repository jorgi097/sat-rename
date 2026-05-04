import os
import shutil

def delete_folders_without_valid_files(base_dir):
    # Recorre el directorio de abajo hacia arriba
    for root, dirs, files in os.walk(base_dir, topdown=False):
        # Verifica si hay archivos con extensión .cer o .key
        has_valid_files = any(file.endswith(('.cer', '.key')) for file in files)
        
        # Si el directorio actual no tiene archivos válidos ni subcarpetas, elimínalo
        if not has_valid_files and not dirs:
            try:
                shutil.rmtree(root)  # Elimina la carpeta y todo su contenido
                print(f"Carpeta eliminada: {root}")
            except Exception as e:
                print(f"No se pudo eliminar la carpeta: {root}. Error: {str(e)}")

if __name__ == "__main__": 
    base_directory = r".\Files"  # Cambia esta ruta según sea necesario
    delete_folders_without_valid_files(base_directory)