from flask import Flask, request, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False

# ------------------ Parte 1 – Teste Funcional ------------------

@app.route('/calculadora', methods=['POST'])
def calculadora():
    dados = request.get_json()

    operacao = dados.get('operacao')
    a = dados.get('a')
    b = dados.get('b')

    if operacao == 'divisao':
        if b == 0:
            return jsonify({"erro": "Não é possível dividir por zero"}), 400
        return jsonify({"resultado": a / b}), 200

    elif operacao == 'multiplicacao':
        return jsonify({"resultado": a * b}), 200

    return jsonify({"erro": "Operação inválida"}), 400


# ------------------  Parte 2 – Teste Exploratório ------------------

usuarios = []

@app.route('/usuarios', methods=['POST'])
def criar_usuario():
    dados = request.get_json()

    nome = dados.get('nome')
    email = dados.get('email')

    if not nome or '@' not in email:
        return jsonify({"erro": "Dados inválidos"}), 400

    usuarios.append(dados)
    return jsonify({"mensagem": "Usuário criado com sucesso"}), 201


# ------------------ Parte 3 – Teste de Regressão ------------------

produtos = [
    {"id": 1, "nome": "Homem-Aranha #1", "categoria": "quadrinhos"},
    {"id": 2, "nome": "Supergirl", "categoria": "quadrinhos"},
    {"id": 3, "nome": "Vingadores: Guerra Infinita", "categoria": "quadrinhos"},
    {"id": 4, "nome": "The Flash", "categoria": "quadrinhos"},
     {"id": 5, "nome": "Camiseta Flash", "categoria": "vestuario"},
    {"id": 6, "nome": "Camiseta Superman", "categoria": "vestuario"},
    {"id": 7, "nome": "Camiseta Lanterna Verde", "categoria": "vestuario"}
]

@app.route('/produtos', methods=['GET'])
def listar_produtos():
    categoria = request.args.get('categoria')

    if categoria:
        filtrados = [p for p in produtos if p["categoria"] == categoria]
        return jsonify(filtrados), 200

    return jsonify(produtos), 200


# ------------------ Parte 4 – Teste Não Funcional------------------

@app.route('/status', methods=['GET'])
def status():
    return jsonify({"status": "ok"}), 200


# ------------------ RODAR A API ------------------

if __name__ == '__main__':
    app.run(debug=True)