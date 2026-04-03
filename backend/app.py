from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

# Permite que o frontend em localhost:8080 consuma a API
CORS(app, resources={r"/api/*": {"origins": "http://localhost:8080"}})

# Dados mockados de clientes
clientes = [
    {"id": 1, "nome": "Lucas Cabrio", "email": "lucas@email.com", "cidade": "São Paulo"},
    {"id": 2, "nome": "Ana Souza", "email": "ana@email.com", "cidade": "Campinas"},
    {"id": 3, "nome": "Carlos Lima", "email": "carlos@email.com", "cidade": "Santos"},
    {"id": 4, "nome": "Juliana Rocha", "email": "juliana@email.com", "cidade": "Sorocaba"}
]

# Dados mockados de funcionários
funcionarios = [
    {"id": 1, "nome": "Marcos Silva", "cargo": "Gerente", "setor": "Administrativo"},
    {"id": 2, "nome": "Fernanda Alves", "cargo": "Analista", "setor": "Financeiro"},
    {"id": 3, "nome": "Roberto Costa", "cargo": "Desenvolvedor", "setor": "TI"},
    {"id": 4, "nome": "Patrícia Gomes", "cargo": "Assistente", "setor": "RH"}
]

@app.route('/api/clientes', methods=['GET'])
def listar_clientes():
    return jsonify(clientes), 200

@app.route('/api/funcionarios', methods=['GET'])
def listar_funcionarios():
    return jsonify(funcionarios), 200

@app.route('/api', methods=['GET'])
def home_api():
    return jsonify({"message": "API Flask funcionando com sucesso!"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)