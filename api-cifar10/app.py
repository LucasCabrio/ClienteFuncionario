import os

import numpy as np
from flask import Flask, jsonify, request
from PIL import Image, UnidentifiedImageError
from tensorflow.keras.models import load_model


app = Flask(__name__)

# Classes oficiais do CIFAR-10, na mesma ordem usada pelo dataset do Keras.
CLASSES_CIFAR10 = [
    "avião",
    "automóvel",
    "pássaro",
    "gato",
    "cervo",
    "cachorro",
    "sapo",
    "cavalo",
    "navio",
    "caminhão",
]

# O modelo e carregado uma unica vez quando a API inicia.
CAMINHO_MODELO = os.path.join(os.path.dirname(__file__), "modelo_cifar10.h5")
if not os.path.exists(CAMINHO_MODELO):
    raise FileNotFoundError(
        "Arquivo modelo_cifar10.h5 nao encontrado. "
        "Execute treinar_modelo.py ou coloque o modelo na pasta do projeto."
    )

modelo = load_model(CAMINHO_MODELO)


def preparar_imagem(arquivo_imagem):
    """Converte a imagem para o formato esperado pelo modelo CIFAR-10."""
    imagem = Image.open(arquivo_imagem).convert("RGB")
    imagem = imagem.resize((32, 32))

    array_imagem = np.array(imagem, dtype=np.float32)
    array_imagem = array_imagem / 255.0

    # Adiciona a dimensao do lote: (32, 32, 3) -> (1, 32, 32, 3).
    array_imagem = np.expand_dims(array_imagem, axis=0)
    return array_imagem


def arquivo_esta_vazio(arquivo):
    """Verifica se o arquivo recebido tem zero bytes."""
    arquivo.stream.seek(0, os.SEEK_END)
    tamanho = arquivo.stream.tell()
    arquivo.stream.seek(0)
    return tamanho == 0


@app.route("/", methods=["GET"])
def inicio():
    """Rota simples para verificar se a API esta online."""
    return jsonify({"mensagem": "API CIFAR-10 funcionando!"})


@app.route("/predict", methods=["POST"])
def predict():
    """Recebe uma imagem no campo 'imagem' e retorna a classe prevista."""
    if "imagem" not in request.files:
        return jsonify({"erro": "Nenhuma imagem foi enviada no campo 'imagem'."}), 400

    arquivo = request.files["imagem"]

    if arquivo.filename == "":
        return jsonify({"erro": "Nenhum arquivo foi selecionado."}), 400

    if arquivo_esta_vazio(arquivo):
        return jsonify({"erro": "O arquivo enviado esta vazio."}), 400

    try:
        imagem_preparada = preparar_imagem(arquivo)
        predicoes = modelo.predict(imagem_preparada, verbose=0)[0]

        classe_id = int(np.argmax(predicoes))
        classe = CLASSES_CIFAR10[classe_id]
        confianca = float(predicoes[classe_id])

        return jsonify(
            {
                "classe_id": classe_id,
                "classe": classe,
                "confianca": confianca,
            }
        )
    except UnidentifiedImageError:
        return jsonify({"erro": "O arquivo enviado nao e uma imagem valida."}), 400
    except Exception as erro:
        return jsonify({"erro": f"Erro ao processar imagem: {str(erro)}"}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
