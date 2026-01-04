import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_data(pokemon_name):
    url = f"{base_url}pokemon/{pokemon_name.lower()}"
    response = requests.get(url)
    print(response.status_code)
    
    if response.status_code == 200:
        return response.json()
        print(f"Data fetched for {pokemon_name} successfully.")
    else:
        return None
        print(f"Failed to fetch data for {pokemon_name}. Status code: {response.status_code}")



pokemon_name = "pikachu"
data = get_pokemon_data(pokemon_name)   

    
if __name__ == "__main__":
    pokemon_name = input("Enter the name of the Pokémon: ")
    data = get_pokemon_data(pokemon_name)
    
    if data:
        print(f"Name: {data['name'].title()}")
        print(f"ID: {data['id']}")
        print("Types:")
        for t in data['types']:
            print(f" - {t['type']['name'].title()}")
        print("Abilities:")
        for ability in data['abilities']:
            print(f" - {ability['ability']['name'].title()}")
    else:
        print("Pokémon not found.")