from db import conectar

conn = conectar()

print("Conexão com PostgreSQL funcionando!")

conn.close()