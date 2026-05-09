# Web Scraping com Classificacao de Frases

Este projeto faz web scraping no site [Quotes to Scrape](https://quotes.toscrape.com/) e classifica as frases coletadas como `positivo` ou `negativo` usando um modelo simples de Machine Learning.

## O que o codigo faz

1. Treina um modelo `MultinomialNB` com frases positivas e negativas.
2. Acessa o site `https://quotes.toscrape.com/`.
3. Coleta as frases da pagina inicial.
4. Transforma cada frase em dados numericos com `CountVectorizer`.
5. Mostra no terminal a classificacao prevista para cada frase.

## Tecnologias usadas

- Python
- Requests
- BeautifulSoup
- Scikit-learn

## Como instalar as dependencias

No terminal, dentro da pasta do projeto, execute:

```powershell
pip install requests beautifulsoup4 scikit-learn
```

## Como rodar

Na pasta `python`, execute:

```powershell
python webscrapling/app.py
```

Ou, se voce estiver dentro da pasta `webscrapling`:

```powershell
python app.py
```

## Exemplo de saida

```text
===== FRASES COLETADAS DO SITE =====

Frase: The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking.
Classificacao: positivo
--------------------------------------------------
```

## Observacao

O modelo usado aqui e simples e foi treinado com poucas frases. Por isso, algumas classificacoes podem parecer estranhas. Para melhorar os resultados, adicione mais exemplos positivos e negativos nas listas `documentos_positivos` e `documentos_negativos` no arquivo `app.py`.
