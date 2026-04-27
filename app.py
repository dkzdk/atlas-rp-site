from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# BANCO
conn = sqlite3.connect("policia.db", check_same_thread=False)
cursor = conn.cursor()

@app.route("/")
def home():
    return "🚔 Sistema de Verificação ATLAS RP Online"

# VERIFICAR CARTEIRA
@app.route("/verificar/<registro>")
def verificar(registro):

    cursor.execute("SELECT user_id, patente, ativo, data_emissao FROM carteira_policial WHERE registro=?", (registro,))
    dados = cursor.fetchone()

    if not dados:
        return "❌ Carteira inválida ou não encontrada"

    user_id, patente, ativo, data = dados

    return f"""
    <h1>🚔 Carteira Policial</h1>
    <p><b>ID:</b> {user_id}</p>
    <p><b>Patente:</b> {patente}</p>
    <p><b>Status:</b> {"ATIVO" if ativo == 1 else "INATIVO"}</p>
    <p><b>Data:</b> {data}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)