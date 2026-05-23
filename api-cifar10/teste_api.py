import requests


URL = "http://127.0.0.1:5000/predict"
CAMINHO_IMAGEM = "gato.jpeg"


def testar_api():
    with open(CAMINHO_IMAGEM, "rb") as imagem:
        arquivos = {"imagem": imagem}
        resposta = requests.post(URL, files=arquivos, timeout=30)

    print("Status:", resposta.status_code)
    print("Resposta:", resposta.json())


if __name__ == "__main__":
    testar_api()
