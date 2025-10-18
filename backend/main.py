"Camada que gerencia o Database"

from typing import Any
import psycopg2
from psycopg2.extras import DictCursor
from flask import Flask, jsonify

class DatabaseManager:
    "Classe de Gerenciamento do database"

    def __init__(self) -> None:
        try:
            self.conn = psycopg2.connect(
                dbname="tutorial",
                user="postgres",
                password="postgres",
                host="127.0.0.1",
                port=5432
            )
            self.cursor = self.conn.cursor(cursor_factory=DictCursor)
            print("Conexão estabelecida com sucesso!")
            
        except Exception as e:
            print(f"Erro na conexão: {e}")
            raise

    def execute_statement(self, statement: str) -> None:
        "Usado para Inserções, Deleções, Alter Tables"
        self.cursor.execute(statement)
        self.conn.commit()

    def execute_select_all(self, query: str) -> list[dict[str, Any]]:
        "Usado para SELECTS no geral"
        self.cursor.execute(query)
        return [dict(item) for item in self.cursor.fetchall()]

    def execute_select_one(self, query: str) -> dict | None:
        "Usado para SELECT com apenas uma linha de resposta"
        self.cursor.execute(query)
        query_result = self.cursor.fetchone()

        if not query_result:
            return None

        return dict(query_result)

# Instancia o banco
db = DatabaseManager()

# Flask
app = Flask(__name__)

@app.route("/autor", methods=["GET"])
def get_autor():
    autores = db.execute_select_all("SELECT * FROM autor")
    return jsonify(autores), 200

if __name__ == "__main__":
    app.run("0.0.0.0", port=8000, debug=False)