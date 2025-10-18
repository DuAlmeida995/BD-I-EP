import psycopg2

print("Tentando conectar...")

try:
    conn = psycopg2.connect(
        dbname="tutorial",
        user="postgres",
        password="postgres",
        host="127.0.0.1",
        port=5432,
        options='-c client_encoding=UTF8'
    )
    print("✅ Conexão bem-sucedida!")
    conn.close()
except Exception as e:
    print("❌ Erro ao conectar:")
    print(repr(e))
