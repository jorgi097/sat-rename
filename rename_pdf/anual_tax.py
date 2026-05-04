import os
from pdf_rename_utils import (
    get_files,
    get_pdf_text,
    contains_all,
    search_group,
    rename_with_collision_counter,
    rename_with_uuid,
    normalize_directory,
    print_file_in_use,
)
from pdf_rename_constants import (
    PHRASE_ACUSE_RECIBO,
    PHRASE_DECLARACION_ANUAL_PM,
    PHRASE_DECLARACION_EJERCICIO,
    PHRASE_PERIODICIDAD_MENSUAL,
    PHRASE_PERIODO_DECLARACION_DEL_EJERCICIO,
    PHRASE_PERIODO_DECLARACION_DEL_EJERCICIO_ASCII,
    REGEX_YEAR_DIGITS,
    REGEX_RFC,
    ERROR_NOT_VALID_ANNUAL_DOC,
    ERROR_NOT_FOUND_YEAR,
    ERROR_NOT_FOUND_RFC,
    INFO_RENAMED_ACUSE_ANUAL,
    INFO_RENAMED_DECLARACION_ANUAL,
    DOC_TYPE_ACUSE_ANUAL,
    DOC_TYPE_DECLARACION_ANUAL,
)


# CHANGE DIRECTORY -----CONFIG-----
directory = normalize_directory("./rename_pdf/files")
extension = ".pdf"

pdf_files = get_files(directory, extension)
for file in pdf_files:
    file_name = os.path.basename(file)
    # GET PDF CONTENT
    text = get_pdf_text(file)

    # GET TYPE
    is_mensual = contains_all(text, PHRASE_PERIODICIDAD_MENSUAL)
    is_anual = (
        contains_all(text, PHRASE_DECLARACION_EJERCICIO)
        or contains_all(text, PHRASE_PERIODO_DECLARACION_DEL_EJERCICIO)
        or contains_all(text, PHRASE_PERIODO_DECLARACION_DEL_EJERCICIO_ASCII)
    )
    is_acuse = not is_mensual and is_anual and contains_all(text, PHRASE_ACUSE_RECIBO, PHRASE_DECLARACION_ANUAL_PM)
    is_declaracion = not is_mensual and is_anual and contains_all(text, PHRASE_DECLARACION_EJERCICIO) and PHRASE_ACUSE_RECIBO not in text

    if not is_acuse and not is_declaracion:
        print(ERROR_NOT_VALID_ANNUAL_DOC.format(file_name=file_name))
        continue
    
    # GET YEAR
    year = search_group(text, REGEX_YEAR_DIGITS, 1)
    if not year:
        print(ERROR_NOT_FOUND_YEAR.format(file_name=file))
        continue
    # Ensure year contains only digits
    year = ''.join(filter(str.isdigit, year))
    if not year:
        print(ERROR_NOT_FOUND_YEAR.format(file_name=file))
        continue

    # GET RFC 
    rfc = search_group(text, REGEX_RFC, 0)
    if not rfc:
        print(ERROR_NOT_FOUND_RFC.format(file_name=file))
        continue

    try:
        file = rename_with_uuid(file, extension)
        file_name = os.path.basename(file)
    except PermissionError:
        print_file_in_use(file_name)
        continue

    if is_acuse:
        try:
            target_path = os.path.join(directory, f'{rfc} - {DOC_TYPE_ACUSE_ANUAL} {year}'.upper() + '.pdf')
            rename_with_collision_counter(file, target_path)
            print(INFO_RENAMED_ACUSE_ANUAL.format(file_name=file_name, year=year))
        except PermissionError:
            print_file_in_use(file)
    if is_declaracion:
        try:
            target_path = os.path.join(directory, f'{rfc} - {DOC_TYPE_DECLARACION_ANUAL} {year}'.upper() + '.pdf')
            rename_with_collision_counter(file, target_path)
            print(INFO_RENAMED_DECLARACION_ANUAL.format(file_name=file_name, year=year))
        except PermissionError:
            print_file_in_use(file)
