import requests
from bs4 import BeautifulSoup
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

documentos_positivos = [
    "good excellent amazing happy wonderful",
    "this is a great and beautiful moment",
    "I love this fantastic experience",
    "success value miracle strong beauty",
    "this is positive and inspiring",
    "wonderful great pleasure success",
    "happy beautiful amazing excellent",
    "this makes me feel good",
    "life is beautiful and full of value",
    "strong and successful person",
]

documentos_negativos = [
    "bad terrible horrible sad awful",
    "this is a negative and boring experience",
    "I hate this terrible situation",
    "failed stupid hated madness",
    "this is very bad and awful",
    "sad horrible boring stupid",
    "terrible failure and pain",
    "this makes me feel bad",
    "life is sad and horrible",
    "awful and negative moment"
]

documentos_treinamento = documentos_positivos + documentos_negativos

rotulos_treinamento = (
    ["positivo"] * len(documentos_positivos)
    + ["negativo"] * len(documentos_negativos)
)


def buscar_frases_site():
    url = "https://quotes.toscrape.com/"
    resposta = requests.get(url)

    if resposta.status_code != 200:
        print("Erro ao acessar o site.")
        return []

    soup = BeautifulSoup(resposta.text, "html.parser")

    frases = []

    quotes = soup.find_all("span", class_="text")

    for quote in quotes:
        texto = quote.get_text().replace("“", "").replace("”", "")
        frases.append(texto)

    return frases

vectorizer = CountVectorizer()

X_treinamento = vectorizer.fit_transform(documentos_treinamento)

modelo = MultinomialNB()

modelo.fit(X_treinamento, rotulos_treinamento)


frases_coletadas = buscar_frases_site()

print("\n===== FRASES COLETADAS DO SITE =====\n")

for frase in frases_coletadas:
    X_frase = vectorizer.transform([frase])
    previsao = modelo.predict(X_frase)

    print("Frase:", frase)
    print("Classificação:", previsao[0])
    print("-" * 50)
