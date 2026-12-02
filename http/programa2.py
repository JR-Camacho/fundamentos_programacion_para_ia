# Consular api de usuarios

import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com/"
ENDPOINT = "users"

URL = BASE_URL + ENDPOINT

# Listar usarios (Consulta GET)
def get_users():
    response = requests.get(URL) # Get request to the API (Esto es para obtener la información de la API)
    if response.status_code == 200:
        return response.json()
    else:
        return "Error: " + str(response.status_code)

# Buscar un unico usuario por ID (Consulta GET)
def get_user_by_id(user_id):
    response = requests.get(URL + "/" + str(user_id)) # Get request to the API (Esto es para obtener la información de la API)
    if response.status_code == 200:
        return response.json()
    else:
        return "Error: " + str(response.status_code)

# Crear un nuevo usuario (Consulta POST)
def create_user(user_data):
    response = requests.post(URL, json=user_data) # Post request to the API (Esto es para enviar la información a la API)
    if response.status_code in [200, 201]:
        return response.json()
    else:
        return "Error: " + str(response.status_code)

# Actualizar un usuario existente (Consulta PUT)
def update_user(user_id, user_data): 
    response = requests.put(URL + "/" + str(user_id), json=user_data) # Put request to the API (Esto es para actualizar la información de la API)
    if response.status_code == 200:
        return response.json()
    else:
        return "Error: " + str(response.status_code)

# Eliminar un usuario (Consulta DELETE)
def delete_user(user_id):
    response = requests.delete(URL + "/" + str(user_id)) # Delete request to the API (Esto es para eliminar la información de la API)
    if response.status_code == 200:
        return "Usuario eliminado correctamente"
    else:
        return "Error: " + str(response.status_code)


user_data = {
  "name": "Jose Rafael",
  "username": "jrcamacho",
  "email": "josecamachoc0303@gmail.com",
  "address": {
    "street": "Calle principal",
    "suite": "Apt. 556",
    "city": "Gwenborough",
    "zipcode": "92998-3874",
    "geo": {
      "lat": "-37.3159",
      "lng": "81.1496"
    }
  },
  "phone": "8294960058",
  "website": None,
  "company": None,
}

users = get_users()
# print(users[0]) # Imprime el primer usuario de la lista
print(json.dumps(users, indent=4)) # Imprime la lista de usuarios en formato JSON con indentación de 4 espacios

user = get_user_by_id(10)
print(json.dumps(user, indent=4)) # Imprime el usuario con ID 1 en formato JSON con indentación de 4 espacios

user = create_user(user_data)

print(json.dumps(user, indent=4)) # Imprime el usuario creado en formato JSON con indentación de 4 espacios

user = update_user(10, user_data)
print(json.dumps(user, indent=4)) # Imprime el usuario actualizado en formato JSON con indentación de 4 espacios

deleted_user = delete_user(10)
print(deleted_user) # Imprime el mensaje de usuario eliminado correctamente o el error


operation = input("Dime que operacion desear realizar: ")
if operation == "listar":
    users = get_users()
    print(json.dumps(users, indent=4))
elif operation == "buscar":
    user_id = input("Dime el ID del usuario que deseas buscar: ")
    user = get_user_by_id(user_id)
    print(json.dumps(user, indent=4))
elif operation == "crear":
    user_data = {
        "name": input("Dime el nombre del usuario: "),
        "username": input("Dime el username del usuario: "),
        "email": input("Dime el email del usuario: "),
        "address": {
            "street": input("Dime la calle del usuario: "),
            "suite": input("Dime la suite del usuario: "),
            "city": input("Dime la ciudad del usuario: "),
            "zipcode": input("Dime el zipcode del usuario: "),
            "geo": {
                "lat": input("Dime la latitud del usuario: "),
                "lng": input("Dime la longitud del usuario: ")
            }
        },
        "phone": input("Dime el telefono del usuario: "),
        "website": input("Dime el website del usuario: "),
        "company": {
            "name": input("Dime el nombre de la empresa del usuario: "),
            "catchPhrase": input("Dime el catchPhrase de la empresa del usuario: "),
            "bs": input("Dime el bs de la empresa del usuario: ")
        }
    }
    user = create_user(user_data)
    print(json.dumps(user, indent=4))
elif operation == "actualizar":
    user_id = input("Dime el ID del usuario que deseas actualizar: ")
    user_data = {
        "name": input("Dime el nombre del usuario: "),
        "username": input("Dime el username del usuario: "),
        "email": input("Dime el email del usuario: "),
        "address": {
            "street": input("Dime la calle del usuario: "),
            "suite": input("Dime la suite del usuario: "),
            "city": input("Dime la ciudad del usuario: "),
            "zipcode": input("Dime el zipcode del usuario: "),
            "geo": {
                "lat": input("Dime la latitud del usuario: "),
                "lng": input("Dime la longitud del usuario: ")
            }
        },
        "phone": input("Dime el telefono del usuario: "),
        "website": input("Dime el website del usuario: "),
        "company": {
            "name": input("Dime el nombre de la empresa del usuario: "),
            "catchPhrase": input("Dime el catchPhrase de la empresa del usuario: "),
            "bs": input("Dime el bs de la empresa del usuario: ")
        }
    }
    user = update_user(user_id, user_data)
    print(json.dumps(user, indent=4))
elif operation == "eliminar":
    user_id = input("Dime el ID del usuario que deseas eliminar: ")
    deleted_user = delete_user(user_id)
    print(deleted_user)

