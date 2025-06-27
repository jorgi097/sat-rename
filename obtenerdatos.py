from cryptography import x509
from cryptography.hazmat.backends import default_backend

def obtener_datos_certificado(ruta_certificado):
    # Leer el archivo .cer
    with open(ruta_certificado, "rb") as archivo:
        contenido_certificado = archivo.read()
    
    # Cargar el certificado
    certificado = x509.load_der_x509_certificate(contenido_certificado, default_backend())
    
    # Obtener datos del certificado
    sujeto = certificado.subject
    emisor = certificado.issuer
    fecha_inicio = certificado.not_valid_before_utc
    fecha_fin = certificado.not_valid_after_utc
    numero_serie = certificado.serial_number

    # Imprimir los datos
    print("Sujeto:", sujeto)
    print("Emisor:", emisor)
    print("Válido desde:", fecha_inicio)
    print("Válido hasta:", fecha_fin)
    print("Número de serie:", numero_serie)

# Ruta al archivo .cer
ruta_certificado = "Files/TRABAJO ONEDRIVE 2025-04-02/CLIENTES/GARCIA CELIS JORGE ENRIQUE/PERSONA FISICA AE/SAT/Renovacion_FIEL_GACJ971003HU5_20240330181526/00001000000706094330.cer"
obtener_datos_certificado(ruta_certificado)