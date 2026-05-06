## código para chamar a API, organizar os dados e salvar os CSVs

## quero usar o requests pra chamar a API e o pandas pra organizar os dados:
import requests
import pandas as pd
## chama a API e busca os dados de um Pokémon:
def fetch_pokemon(pokemon_id):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"
    response = requests.get(url)
    return response.json()
## função que busca os 20 pokemóns:
def fetch_todos_pokemons():
    pokemons = []
    for i in range(1, 21):
        print(f"Buscando pokémon #{i}...")
        pokemons.append(fetch_pokemon(i))
    return pokemons
## Montando a tabela dim_pokemon
def build_dim_pokemon(pokemons):
    dados = []
    for p in pokemons:
        dados.append({
            "pokemon_id": p["id"],
            "name": p["name"],
            "height": p["height"],
            "weight": p["weight"]
        })
    return pd.DataFrame(dados) ## Converte a lista/dicionários em tabelas DataFrames
## Montando a tabela dim_types
def build_dim_types(pokemons): 
    dados = []
    seen_types = set()
    for p in pokemons:
        for slot in p["types"]:
            type_id = int(slot["type"]["url"].rstrip("/").split("/")[-1])
            type_name = slot["type"]["name"]
            if type_id not in seen_types:
                seen_types.add(type_id)
                dados.append({
                    "type_id": type_id,
                    "type_name": type_name
                })
    return pd.DataFrame(dados)
## Montando a tabela dim_stats
def build_dim_stats(pokemons):
    dados = []
    for p in pokemons:
        row = {"pokemon_id": p["id"]}
        for stat in p["stats"]:
            col = stat["stat"]["name"].replace("-", "_")
            row[col] = stat["base_stat"]
        dados.append(row)
    return pd.DataFrame(dados)
## Juntando tudo e salvando os CSVs no data/
def main():
    pokemons = fetch_todos_pokemons()
    
    dim_pokemon = build_dim_pokemon(pokemons)
    dim_types = build_dim_types(pokemons)
    dim_stats = build_dim_stats(pokemons)
    
    dim_pokemon.to_csv("data/dim_pokemon.csv", index=False)
    dim_types.to_csv("data/dim_types.csv", index=False)
    dim_stats.to_csv("data/dim_stats.csv", index=False)
    
    print("CSVs salvos com sucesso!")

main()

