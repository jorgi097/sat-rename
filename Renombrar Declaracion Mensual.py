from PyPDF2 import PdfReader
import re
import os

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
directory = "C:/Users/jorge.garcia/Downloads"
directory_content = os.listdir(directory)
pdf_files = [file for file in directory_content if file.endswith(extension)]


for file in pdf_files:
    # GET CONTENT
    reader = PdfReader(directory + "/"+ file)
    number_of_pages = len(reader.pages)
    page = reader.pages[0]
    text = page.extract_text()
    text = text.lower()

    # GET TYPE
    is_acuse = "acuse de recibo" in text
    is_declaracion = "Declaración Provisional o Definitiva de Impuestos Federales".lower() in text and "acuse de recibo" not in text

    if not is_acuse and not is_declaracion:
        print(f"El archivo {file} no es un acuse de recibo ni una declaración provisional o definitiva.")
        continue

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
            os.rename(os.path.join(directory, file), os.path.join(directory, f'acuse {year}-{replace_months(month)}'.upper() + '.pdf'))
            print(f"Archivo {file} renombrado a acuse {year}-{replace_months(month)}.pdf")
        except PermissionError:
            print(f"El archivo {file} esta siendo utilizado por otro progrma.")
            print(f"Cierre el programa y corra este script de nuevo.")

    if is_declaracion:
        try:
            os.rename(os.path.join(directory, file), os.path.join(directory, f'declaracion {year}-{replace_months(month)}'.upper() + '.pdf'))
            print(f"Archivo {file} renombrado a declaracion {year}-{replace_months(month)}.pdf")
        except PermissionError:
            print(f"El archivo {file} esta siendo utilizado por otro progrma.")
            print(f"Cierre el programa y corra este script de nuevo.")