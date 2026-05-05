import requests
import json

url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

response = requests.get(url)
print(response)


if response.status_code == 200:
    dados_json = response.json()
    dados_reastaurantes = {}
    for item in dados_json:
        nome_do_restaurante = item['Company']
        if nome_do_restaurante not in dados_reastaurantes:
            dados_reastaurantes[nome_do_restaurante] = []
        

        dados_reastaurantes[nome_do_restaurante].append({
            'Item': item['Item'],
            'Price': item['price'],
            'Description': item['description']
        })

else:
    print(f'O erro foi {response.status_code}')


for nome_do_restaurante, itens in dados_reastaurantes.items():
    nome_do_arquivo = f'{nome_do_restaurante}.json'
    with open(nome_do_arquivo, 'w') as arquivo_restaurante: 
        json.dump(itens, arquivo_restaurante, indent=4)