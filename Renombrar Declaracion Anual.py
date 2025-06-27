from PyPDF2 import PdfReader
import re
import os
import uuid


# GET ALL FILES WITH A SPECIFIC EXTENSION IN A DIRECTORY
def get_files(directory, extension):
    directory_content = os.listdir(directory)
    directory_content = [f'{directory}{file}' for file in directory_content]
    pdf_files = [file for file in directory_content if file.endswith(extension)]
    return pdf_files


# CHANGE DIRECTORY -----CONFIG-----
directory = "C:/Users/jgarcia/Downloads/"
extension = ".pdf"


# RENAME WITH UUID TO AVOID CONFLICTS
pdf_files = get_files(directory, extension)

for file in pdf_files:
    try:
        new_name = f'{directory}{uuid.uuid4()}.pdf'
        os.rename(file, new_name)
    except PermissionError:
            print(f"El archivo {file} esta siendo utilizado por otro programa.")
            print(f"Cierre el programa y corra este script de nuevo.")


pdf_files = get_files(directory, extension)
for file in pdf_files:
    # GET PDF CONTENT
    reader = PdfReader(file)
    number_of_pages = len(reader.pages)
    page = reader.pages[0]
    text = page.extract_text()
    text = text.lower()

    # GET TYPE
    is_acuse = "ACUSE DE RECIBO".lower() in text and "Declaración Anual de Personas Morales".lower() in text
    is_declaracion = "DECLARACIÓN DEL EJERCICIO".lower() in text and "ACUSE DE RECIBO".lower() not in text
    
    # GET YEAR
    match_year = re.search(r'ejercicio:\s*(\d*)\s*', text)
    year = match_year.group(1)

    # GET RFC 
    match_rfc = re.search(r"[a-zñ&]{3,4}[0-9]{2}(0[1-9]|1[0-2])(0[1-9]|[12][0-9]|3[01])[a-z0-9]{2}[0-9a]", text)
    if match_rfc:
        rfc = match_rfc.group(0)

    # RENAME FILES FUNCTION
    def rename_file(file, rfc, year, doc_type):
        new_name = f'{directory}{rfc} - {doc_type} {year}'.upper() + '.pdf'
        counter = 1
        while os.path.exists(new_name):
            new_name = f'{directory}{rfc} - {doc_type} {year} ({counter})'.upper() + '.pdf'
            counter += 1
        try:
            os.rename(file, new_name)
        except PermissionError:
            print(f"El archivo {file} esta siendo utilizado por otro programa.")
            print(f"Cierre el programa y corra este script de nuevo.")

    # RENAME FILES
    if is_acuse:
        rename_file(file, rfc, year, "ACUSE ANUAL")
    if is_declaracion:
        rename_file(file, rfc, year, "DECLARACION ANUAL")
