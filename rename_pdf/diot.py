import os
from pdf_rename_utils import (
    get_files,
    get_pdf_text,
    contains_all,
    search_group,
    rename_with_uuid,
    rename_with_collision_counter,
    replace_months,
    normalize_directory,
    print_file_in_use,
)
from pdf_rename_constants import (
    MONTHS,
    PHRASE_ACUSE_RECIBO,
    PHRASE_DIOT,
    REGEX_PERIOD_MONTH,
    REGEX_YEAR,
    ERROR_NOT_VALID_DIOT_DOC,
    ERROR_NOT_FOUND_PERIOD,
    ERROR_NOT_FOUND_YEAR,
    INFO_RENAMED_ACUSE_DIOT,
    INFO_RENAMED_DECLARACION_DIOT,
    DOC_TYPE_ACUSE_DIOT,
    DOC_TYPE_DECLARACION_DIOT,
)

# LIST FILES IN FOLDER
extension = ".pdf"
directory = normalize_directory("./files")
pdf_files = get_files(directory, extension, full_path=True)




for file in pdf_files:
    # GET CONTENT
    text = get_pdf_text(file)
    file_name = os.path.basename(file)

    # GET TYPE
    is_acuse = contains_all(text, PHRASE_ACUSE_RECIBO, PHRASE_DIOT)
    is_declaracion = contains_all(text, PHRASE_DIOT) and PHRASE_ACUSE_RECIBO not in text

    if not (is_acuse or is_declaracion):
        print(ERROR_NOT_VALID_DIOT_DOC.format(file_name=file_name))
        continue
    
    try:
        file = rename_with_uuid(file, extension)
        file_name = os.path.basename(file)
    except PermissionError:
            print_file_in_use(file_name)

    # GET MONTH
    month = search_group(text, REGEX_PERIOD_MONTH)
    if not month:
        print(ERROR_NOT_FOUND_PERIOD.format(file_name=file_name))
        continue
    
    # GET YEAR
    year = search_group(text, REGEX_YEAR)
    if not year:
        print(ERROR_NOT_FOUND_YEAR.format(file_name=file_name))
        continue
    # Ensure year contains only digits
    year = ''.join(filter(str.isdigit, year))
    if not year:
        print(ERROR_NOT_FOUND_YEAR.format(file_name=file_name))
        continue
    month_num = replace_months(month, MONTHS)
    
    if is_acuse:
        try:
            target_path = os.path.join(directory, f'{DOC_TYPE_ACUSE_DIOT} {year}-{month_num}'.upper() + '.pdf')
            rename_with_collision_counter(file, target_path)
            print(INFO_RENAMED_ACUSE_DIOT.format(file_name=file_name, year=year, month_num=month_num))
        except PermissionError:
            print_file_in_use(file_name)
    
    if is_declaracion:
        try:
            target_path = os.path.join(directory, f'{DOC_TYPE_DECLARACION_DIOT} {year}-{month_num}'.upper() + '.pdf')
            rename_with_collision_counter(file, target_path)
            print(INFO_RENAMED_DECLARACION_DIOT.format(file_name=file_name, year=year, month_num=month_num))
        except PermissionError:
            print_file_in_use(file_name)