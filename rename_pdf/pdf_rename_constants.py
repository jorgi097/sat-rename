# Month normalization map used by declaration scripts.
MONTHS = {
    "enero": "01",
    "febrero": "02",
    "marzo": "03",
    "abril": "04",
    "mayo": "05",
    "junio": "06",
    "julio": "07",
    "agosto": "08",
    "septiembre": "09",
    "octubre": "10",
    "noviembre": "11",
    "diciembre": "12",
}

# Phrases used for document type detection.
PHRASE_ACUSE_RECIBO = "acuse de recibo"
PHRASE_DECLARACION_ANUAL_PM = "declaración anual de personas morales"
PHRASE_DECLARACION_EJERCICIO = "declaración del ejercicio"
PHRASE_DECLARACION_PROVISIONAL = "declaración provisional o definitiva de impuestos federales"
PHRASE_DIOT = "declaración informativa de operaciones con terceros (diot)"
PHRASE_USO_CFDI = "uso cfdi"
PHRASE_PERIODICIDAD_MENSUAL = "periodicidad: mensual"
PHRASE_PERIODO_DECLARACION_DEL_EJERCICIO = "período de la declaración: del ejercicio"
PHRASE_PERIODO_DECLARACION_DEL_EJERCICIO_ASCII = "periodo de la declaracion: del ejercicio"

# Regex extractors for common declaration fields.
REGEX_PERIOD_MONTH = r"período de la declaración:\s*(\w+)"
REGEX_YEAR = r"ejercicio:\s*(\w+)"
REGEX_YEAR_DIGITS = r"ejercicio:\s*(\d+)"
REGEX_RFC = r"[a-zñ&]{3,4}[0-9]{2}(0[1-9]|1[0-2])(0[1-9]|[12][0-9]|3[01])[a-z0-9]{2}[0-9a]"

# Error and validation texts.
ERROR_FILE_IN_USE = "El archivo {file_name} esta siendo utilizado por otro programa."
ERROR_CLOSE_PROGRAM = "Cierre el programa y corra este script de nuevo."
ERROR_NOT_FOUND_PERIOD = "No se encontro el periodo en {file_name}."
ERROR_NOT_FOUND_YEAR = "No se encontro el ejercicio en {file_name}."
ERROR_NOT_FOUND_RFC = "No se encontro RFC en {file_name}."
ERROR_NOT_VALID_ANNUAL_DOC = "El archivo {file_name} no corresponde a una declaración anual."
ERROR_NOT_VALID_MONTHLY_DOC = "El archivo {file_name} no es un acuse de recibo ni una declaración provisional o definitiva."
ERROR_NOT_VALID_DIOT_DOC = "El archivo {file_name} no es un acuse o una declaración."
ERROR_FILE_READ = "El archivo {file_name} no se pudo leer correctamente"
ERROR_INVALID_RFC = "{rfc} no es un RFC valido"
ERROR_SELECT_FOLDER_AND_RFC = "Seleccione una carpeta e ingrese un RFC valido"

# Informational success texts.
INFO_RENAMED_ACUSE = "Archivo {file_name} renombrado a acuse {year}-{month_num}.pdf"
INFO_RENAMED_DECLARACION = "Archivo {file_name} renombrado a declaracion {year}-{month_num}.pdf"
INFO_RENAMED_ACUSE_DIOT = "El archivo {file_name} ha sido renombrado a acuse {year}-{month_num}.pdf"
INFO_RENAMED_DECLARACION_DIOT = "El archivo {file_name} ha sido renombrado a declaracion {year}-{month_num}.pdf"
INFO_RENAMED_ACUSE_ANUAL = "El archivo {file_name} ha sido renombrado a acuse anual {year}.pdf"
INFO_RENAMED_DECLARACION_ANUAL = "El archivo {file_name} ha sido renombrado a declaracion anual {year}.pdf"

# Output document labels.
DOC_TYPE_ACUSE_ANUAL = "ACUSE ANUAL"
DOC_TYPE_DECLARACION_ANUAL = "DECLARACION ANUAL"
DOC_TYPE_ACUSE_MENSUAL = "acuse"
DOC_TYPE_DECLARACION_MENSUAL = "declaracion"
DOC_TYPE_ACUSE_DIOT = "acuse"
DOC_TYPE_DECLARACION_DIOT = "declaracion"