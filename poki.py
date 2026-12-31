import requests

URL="https://pokeapi.co/api/v2/"

def get_pokemon(pokemon):
    url=f"{URL}/pokemon/{pokemon}"
    response = requests.get(url)

    if response.status_code == 200:
        pokemon_data=response.json()
        return pokemon_data
    else:
        print(f"Failed to get pokemon due to {response.status_code}")

print("Enter the pokemon you want")
name=input()

get_pokemon(name)
pokemon_info= get_pokemon(name)
prop=""

if pokemon_info:
    while prop!="0":

       print("Enter property to print or 0 to quit")
       prop=input()
       if prop=="0":
         exit()
       else:
         print(f"{prop} : {pokemon_info[prop]}")


