from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)

CORS(app)


# Abre a página HTML
@app.route("/")
def inicio():
    return render_template("clube-linha-de-fogo.html")


# Login de demonstração
@app.route("/login", methods=["POST"])
def login():

    dados = request.json

    email = dados.get("email")
    senha = dados.get("senha")

    print("Novo login:")
    print("Email:", email)
    print("Senha:", senha)

    # Aceita qualquer login (apenas estudo)
    return jsonify({
        "sucesso": True
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )