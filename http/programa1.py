
import json

datos_entrantes = """
[
  {
    "name": "Jose",
    "last_name": "Camacho",
    "age": 30,
    "languages": [
      "English",
      "Spanish"
    ],
    "is_student": false,
    "profile_url": "https://www.oneair.es/aviones-airbus/",
     "ocupation": "Teacher"
  },
  {
    "name": "Jose",
    "last_name": "Custodio",
    "age": 25,
    "languages": [
      "Spanish"
    ],
    "is_student": true,
    "profile_url": "https://www.oneair.es/aviones-airbus/",
    "ocupation": null 
  }
]
"""

datos_parseados = json.loads(datos_entrantes)

print(datos_parseados)

print(len(datos_parseados))

print(datos_parseados[0].get("is_student"))


api_base_url = "https://api.example.com/"
api_endpoint = "users"

api = api_base_url + api_endpoint

nuevo_usuario =  {
    "name": "Jose",
    "last_name": "Ortiz",
    "age": 32,
    "languages": [
      "English",
    ],
    "is_student": True,
    "profile_url": "https://www.oneair.es/aviones-airbus/",
     "ocupation": "Programmer"
  }

# POST

# PUT
