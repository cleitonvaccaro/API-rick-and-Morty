import requests as api

UrlBase = 'https://rickandmortyapi.com/api/character'

def buscar_personagem(nome):
  try:
    response = api.get(UrlBase, params={"name":nome})
    response.raise_for_status()
    data = response.json()
 
    if data["results"]:
      for personagem in data["results"]:
        print("="*40)
        print(f"Nome:{personagem['name']}")
        print(f"Status:{personagem['status']}")
        print(f"Espécie:{personagem['species']}")
        print(f"Gênero:{personagem['gender']}")
        print(f"Espisódio:{personagem['episode']}")
    else:
      print("Nenhum Personagem encontrado")
    
  except api.exceptions.RequestException as e:
   print(f"erro na requisição: {e}")

nome = input("digite o nome de um personagem: ")

buscar_personagem(nome)

