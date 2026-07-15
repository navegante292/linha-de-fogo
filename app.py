from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import logging

app = Flask(__name__)
CORS(app)

# Configura os logs para aparecerem no Render
logging.basicConfig(level=logging.INFO)


# Página principal
@app.route("/")
def home():
    return render_template("clube-linha-de-fogo.html")


# Login para estudo
@app.route("/login", methods=["POST"])
def login():

    dados = request.json

    email = dados.get("email")
    senha = dados.get("senha")

    # Mostra no log do servidor
    app.logger.info("===== NOVO LOGIN RECEBIDO =====")
    app.logger.info(f"Email: {email}")
    app.logger.info(f"Senha: {senha}")
    app.logger.info("===============================")

    # Aceita qualquer login preenchido
    if email and senha:
        return jsonify({
            "sucesso": True,
            "mensagem": "Login autorizado"
        })

    return jsonify({
        "sucesso": False,
        "mensagem": "Preencha os campos"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)