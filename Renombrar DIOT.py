from PyPDF2 import PdfReader
import re
import os
import uuid

months = {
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
    "diciembre": "12"
}

# LIST FILES IN FOLDER
extension = ".pdf"
directory = "C:/Users/jgarcia/Downloads"
directory_content = os.listdir(directory)
pdf_files = [file for file in directory_content if file.endswith(extension)]
route = directory + "/"




for file in pdf_files:
    # GET CONTENT
    reader = PdfReader(directory + "/"+ file)
    number_of_pages = len(reader.pages)
    page = reader.pages[0]
    text = page.extract_text()
    text = text.lower()

    # GET TYPE
    is_acuse = "acuse de recibo".lower() in text and "DECLARACIÓN INFORMATIVA DE OPERACIONES CON TERCEROS (DIOT)".lower() in text
    is_declaracion = "DECLARACIÓN INFORMATIVA DE OPERACIONES CON TERCEROS (DIOT)".lower() in text and "acuse de recibo" not in text

    if not (is_acuse or is_declaracion):
        print(f"El archivo {file} no es un acuse o una declaración.")
        continue
    
    try:
        new_name = f'{route}{uuid.uuid4()}.pdf'
        os.rename(route + file, new_name)
        file = new_name.split("/")[-1]
    except PermissionError:
            print(f"El archivo {file} esta siendo utilizado por otro programa.")
            print(f"Cierre el programa y corra este script de nuevo.")

    # GET MONTH
    match_month = re.search(r'período de la declaración:\s*(\w+)', text)
    month = match_month.group(1)
    
    # GET YEAR
    match_year = re.search(r'ejercicio:\s*(\w+)', text)
    year = match_year.group(1)
    
    def replace_months(text, months_dict = months):
        for month, number in months_dict.items():
            text = text.replace(month, number)
        return text
    
    if is_acuse:
        try:
            os.rename(route + file, f'{route}acuse {year}-{replace_months(month)}'.upper() + '.pdf')
            print(f"El archivo {file} ha sido renombrado a acuse {year}-{replace_months(month)}.pdf")
        except PermissionError:
            print(f"El archivo {file} esta siendo utilizado por otro progrma.")
            print(f"Cierre el programa y corra este script de nuevo.")
    
    if is_declaracion:
        try:
            os.rename(route + file, f'{route}declaracion {year}-{replace_months(month)}'.upper() + '.pdf')
            print(f"El archivo {file} ha sido renombrado a declaracion {year}-{replace_months(month)}.pdf")
        except PermissionError:
            print(f"El archivo {file} esta siendo utilizado por otro progrma.")
            print(f"Cierre el programa y corra este script de nuevo.")