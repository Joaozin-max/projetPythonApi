from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get("/api/hello")
def hello_word():
    return {'hello': 'world'}


@app.get("/api/restaurantes/")
def get_restaurantes(restaurantes: str =   Query(None)):
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'
    response = requests.get(url)


    if response.status_code == 200:
        dados_json = response.json()
        if restaurantes is None:  
            return{'Dados': dados_json}  

        dados_restaurantes = []
        for item in dados_json:
            if item['Company'] == restaurantes:
                dados_restaurantes.append({
                    'Item': item['Item'],
                    'Price': item['price'],
                    'Description': item['description']
                })
        return {'Restaurante': restaurantes, 'Cardápio': dados_restaurantes}

    else:
        return {'Erro': f' {response.status_code} - {response.text}'}