from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


# Página principal
@app.route("/")
def home():
    return render_template("clube-linha-de-fogo.html")


# Login livre para estudo
@app.route("/login", methods=["POST"])
def login():

    dados = request.json

    email = dados.get("email")
    senha = dados.get("senha")

    # Aceita qualquer coisa digitada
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
    app.run(host="0.0.0.0", port=5000)