from flask import Flask, render_template, redirect, url_for, session
from flask import request

app = Flask(__name__)
app.secret_key = "chave-super-secreta"  # troque por outra na vida real

# "Banco de dados" simples em memória
PRODUTOS = [
    {"id": 1, "nome": "Luva de Boxe", "preco": 199.90},
    {"id": 2, "nome": "Kimono Jiu-Jitsu", "preco": 349.90},
    {"id": 3, "nome": "Protetor Bucal", "preco": 29.90},
    {"id": 4, "nome": "Caneleira Muay Thai", "preco": 149.90},
    {"id": 5, "nome": "Bandagem Elástica", "preco": 39.90},
]

def inicializar_carrinho():
    if "carrinho" not in session:
        session["carrinho"] = []

@app.route("/")
def index():
    inicializar_carrinho()
    return render_template("index.html", produtos=PRODUTOS)

@app.route("/adicionar/<int:produto_id>", methods=["POST"])
def adicionar(produto_id):
    inicializar_carrinho()
    # procura o produto
    produto = next((p for p in PRODUTOS if p["id"] == produto_id), None)
    if produto:
        session["carrinho"].append(produto_id)
        session.modified = True
    return redirect(url_for("index"))

@app.route("/carrinho")
def carrinho():
    inicializar_carrinho()
    ids = session.get("carrinho", [])

    # monta lista de produtos do carrinho
    itens = []
    total = 0.0

    for pid in ids:
        produto = next((p for p in PRODUTOS if p["id"] == pid), None)
        if produto:
            itens.append(produto)
            total += produto["preco"]

    return render_template("carrinho.html", itens=itens, total=total)

@app.route("/limpar_carrinho", methods=["POST"])
def limpar_carrinho():
    session["carrinho"] = []
    session.modified = True
    return redirect(url_for("carrinho"))

if __name__ == "__main__":
    app.run(debug=True)
