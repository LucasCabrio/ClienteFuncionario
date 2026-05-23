# API CIFAR-10 com Flask e TensorFlow

Este projeto cria uma API local em Python usando Flask para reconhecer imagens com um modelo TensorFlow/Keras salvo no arquivo `modelo_cifar10.h5`.

O modelo usado pela API foi treinado com o dataset CIFAR-10, portanto ele reconhece apenas as 10 classes desse dataset.

## Arquivos do projeto

- `app.py`: API Flask com as rotas `/` e `/predict`.
- `treinar_modelo.py`: script para treinar uma CNN simples com CIFAR-10 e salvar `modelo_cifar10.h5`.
- `teste_api.py`: script para enviar uma imagem local para a API.
- `requirements.txt`: dependencias do projeto.
- `modelo_cifar10.h5`: arquivo do modelo treinado, gerado pelo script de treinamento.

## Classes reconhecidas

O modelo consegue reconhecer somente estas classes do CIFAR-10:

```python
['avião', 'automóvel', 'pássaro', 'gato', 'cervo', 'cachorro', 'sapo', 'cavalo', 'navio', 'caminhão']
```

Mesmo que seja enviada uma imagem de outro objeto, a API vai escolher uma dessas 10 classes, pois o modelo foi treinado apenas com elas.

## Como instalar no Windows

Abra o PowerShell na pasta do projeto:

```powershell
cd api-cifar10
```

Verifique se o Python 3.12 esta disponivel:

```powershell
py -3.12 --version
```

Instale as dependencias:

```powershell
py -3.12 -m pip install -r requirements.txt
```

## Como gerar o modelo

Se voce ainda nao tiver o arquivo `modelo_cifar10.h5`, execute:

```powershell
py -3.12 treinar_modelo.py
```

Esse comando treina uma CNN simples com o CIFAR-10 e salva o modelo como `modelo_cifar10.h5`.

## Como executar a API

Com o arquivo `modelo_cifar10.h5` na pasta do projeto, execute:

```powershell
py -3.12 app.py
```

A API ficara disponivel em:

```text
http://127.0.0.1:5000
```

Para testar se esta funcionando, acesse no navegador:

```text
http://127.0.0.1:5000/
```

## Como testar pelo Postman

1. Abra o Postman.
2. Crie uma requisicao do tipo `POST`.
3. Use a URL:

```text
http://127.0.0.1:5000/predict
```

4. Va em `Body`.
5. Selecione `form-data`.
6. Crie um campo chamado `imagem`.
7. No tipo do campo, selecione `File`.
8. Escolha uma imagem do computador.
9. Envie a requisicao.

A resposta sera um JSON parecido com:

```json
{
  "classe_id": 3,
  "classe": "gato",
  "confianca": 0.87
}
```

## Como testar pelo arquivo teste_api.py

Coloque uma imagem chamada `gato.jpeg` na pasta do projeto e deixe a API rodando em outro terminal.

Depois execute:

```powershell
py -3.12 teste_api.py
```

O script envia a imagem para a rota `/predict` usando o campo `imagem` e mostra a resposta da API no terminal.

## Observacoes importantes

- O modelo nao e treinado dentro do `app.py`.
- O `app.py` apenas carrega o arquivo `modelo_cifar10.h5`.
- O modelo e carregado uma unica vez quando a API inicia.
- A imagem enviada para `/predict` e convertida para RGB, redimensionada para 32x32, transformada em array NumPy, normalizada dividindo por 255.0 e enviada ao modelo no formato `(1, 32, 32, 3)`.
