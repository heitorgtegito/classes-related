import sqlite3

conn = sqlite3.connect("agenda.db")
cursor = conn.cursor()

print("ATENDIMENTOS:")
cursor.execute("SELECT * FROM atendimento")
for linha in cursor.fetchall():
    print(linha)

print("\nSERVIÇOS:")
cursor.execute("SELECT * FROM servico")
for linha in cursor.fetchall():
    print(linha)

print("\nITENS DE ATENDIMENTO:")
cursor.execute("SELECT * FROM atendimentoitem")
for linha in cursor.fetchall():
    print(linha)

conn.close()