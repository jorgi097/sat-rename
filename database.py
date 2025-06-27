import sqlite3

connection = sqlite3.connect("conta.db")
print(connection.total_changes)
cursor = connection.cursor()




# cursor.execute("""
# INSERT INTO clientes (razon_social, rfc) VALUES ('GRECIA JAREMY DUEÑAS MANCILLA', 'DUMG98101717A');
# """)


cursor.execute("""
SELECT * FROM clientes;
""")

rows = cursor.fetchall()
for row in rows:
	print(row)

