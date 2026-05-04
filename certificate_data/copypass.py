import os
import shutil

print(os.getcwd())

def copiar_archivos(lista_txt, carpeta_destino):
    """
    Copia los archivos listados en un archivo .txt a una carpeta específica.

    :param lista_txt: Ruta al archivo .txt que contiene las rutas de los archivos a copiar.
    :param carpeta_destino: Ruta a la carpeta donde se copiarán los archivos.
    """
    # Verificar si la carpeta de destino existe, si no, crearla
    if not os.path.exists(carpeta_destino):
        os.makedirs(carpeta_destino)

    # Leer el archivo .txt
    with open(lista_txt, 'r', encoding="utf-8") as archivo:
        rutas = archivo.readlines()

    # Copiar cada archivo listado en el .txt
    for ruta in rutas:
        ruta = ruta.strip()  # Eliminar espacios o saltos de línea
        ruta = "./Files/" + ruta
        if os.path.isfile(ruta):  # Verificar si el archivo existe
            try:
                shutil.copy(ruta, carpeta_destino)
                print(f"Archivo copiado: {ruta}")
            except Exception as e:
                print(f"Error al copiar {ruta}: {e}")
        else:
            print(f"Archivo no encontrado: {ruta}")

# Ejemplo de uso
if __name__ == "__main__":
    lista_txt = "./Files/pass.txt"  # Cambia esto por la ruta de tu archivo .txt
    carpeta_destino = "./Files/pass"  # Cambia esto por tu carpeta de destino
    copiar_archivos(lista_txt, carpeta_destino)