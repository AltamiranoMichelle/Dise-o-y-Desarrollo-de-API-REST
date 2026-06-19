import requests
import json

BASE_URL = "http://localhost:8000/api"

def test_generos():
    print("=== TESTING GÉNEROS ===")
    
    #Crear género musical
    nuevo_genero = {
        "nombre": "Rock",
        "descripcion": "Género musical rock"
    }
    response = requests.post(f"{BASE_URL}/generos/", json=nuevo_genero)
    print(f"POST /generos/ - Status: {response.status_code}")
    if response.status_code == 201:
        print(f"Género creado: {response.json()}")
    
    #Lista de todos los generos musicales
    response = requests.get(f"{BASE_URL}/generos/")
    print(f"GET /generos/ - Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Géneros: {json.dumps(response.json(), indent=2)}")

def test_artistas():
    print("\n=== TESTING ARTISTAS ===")
    
    #Crear un artista
    nuevo_artista = {
        "nombre": "The Warning",
        "tipo": "BANDA",
        "pais_origen": "México",
        "año_formacion": 2013,
        "biografia": "Banda de rock mexicana formada por tres hermanas"
    }
    response = requests.post(f"{BASE_URL}/artistas/", json=nuevo_artista)
    print(f"POST /artistas/ - Status: {response.status_code}")
    if response.status_code == 201:
        print(f"Artista creado: {response.json()}")
    
    #Listar artistas
    response = requests.get(f"{BASE_URL}/artistas/")
    print(f"GET /artistas/ - Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Artistas: {json.dumps(response.json(), indent=2)}")
    
    #Filtro por país
    response = requests.get(f"{BASE_URL}/artistas/?pais_origen=México")
    print(f"GET /artistas/?pais_origen=México - Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Artistas mexicanos: {json.dumps(response.json(), indent=2)}")

def test_albumes():
    print("\n=== TESTING ÁLBUMES ===")
    
    #Crear un álbum
    nuevo_album = {
        "titulo": "ERROR",
        "año_lanzamiento": 2022,
        "descripcion": "Tercer álbum de estudio de The Warning"
    }
    response = requests.post(f"{BASE_URL}/albumes/", json=nuevo_album)
    print(f"POST /albumes/ - Status: {response.status_code}")
    
    #Listar álbumes
    response = requests.get(f"{BASE_URL}/albumes/")
    print(f"GET /albumes/ - Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Álbumes: {json.dumps(response.json(), indent=2)}")

def test_canciones():
    print("\n=== TESTING CANCIONES ===")
    
    #Crear una canción
    nueva_cancion = {
        "titulo": "CHOKE",
        "duracion": "00:03:20",
        "numero_pista": 1,
        "reproducciones": 1000000
    }
    response = requests.post(f"{BASE_URL}/canciones/", json=nueva_cancion)
    print(f"POST /canciones/ - Status: {response.status_code}")
    
    #Listar canciones
    response = requests.get(f"{BASE_URL}/canciones/")
    print(f"GET /canciones/ - Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Canciones: {json.dumps(response.json(), indent=2)}")

if __name__ == "__main__":
    print(" INICIANDO PRUEBAS DE API")
    print("=" * 50)
    test_generos()
    test_artistas()
    test_albumes()
    test_canciones()
    print("\n PRUEBAS COMPLETADAS")