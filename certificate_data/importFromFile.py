import pandas as pd
import sqlite3

# Leer el archivo Excel
File = pd.ExcelFile('BASE DE DATOS.xlsx')
print(File.sheet_names)

# Leer la hoja 'MORAL'
moral_df = File.parse('FISICA')
print(moral_df)

# Conectar a la base de datos SQLite
connection = sqlite3.connect("conta.db")
cursor = connection.cursor()

# # Insertar los datos en la tabla 'clientes'
# for _, row in moral_df.iterrows():
#     razon_social = row['NOMBRE']
#     rfc = row['RFC']
#     cursor.execute("""
#         INSERT INTO clientes (razon_social, rfc) VALUES (?, ?);
#     """, (razon_social, rfc))


# # Insertar los datos en las tablas 'fiel', 'ciec' y 'sellos'
# for _, row in moral_df.iterrows():
#     razon_social = row['NOMBRE']
#     rfc = row['RFC']
#     ciec = row['CIEC']
#     fiel = row['FIEL']
#     sellos = row['SELLOS']

#     # Buscar el id del cliente en la tabla 'clientes'
#     cursor.execute("SELECT id FROM clientes WHERE razon_social = ?", (razon_social,))
#     cliente = cursor.fetchone()

#     if cliente:
#         cliente_id = cliente[0]
#         # Insertar los datos en la tabla 'ciec'
#         cursor.execute("""
#             INSERT INTO ciec (cliente_id, password) VALUES (?, ?);
#         """, (cliente_id, ciec))

#         # Insertar los datos en la tabla 'fiel'
#         cursor.execute("""
#             INSERT INTO fiel (cliente_id, password) VALUES (?, ?);
#         """, (cliente_id, fiel))

#         # Insertar los datos en la tabla 'sellos'
#         cursor.execute("""
#             INSERT INTO sellos (cliente_id, password) VALUES (?, ?);
#         """, (cliente_id, sellos))

# Confirmar los cambios y cerrar la conexión
connection.commit()
connection.close()