import requests

# --- BLOQUE 1: PRUEBAS PARA POSTS ---

def test_get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

     # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 200
    assert len(response.json()) == 100
    # Validar estructura
    assert "userId" in response.json()[0]
    
    print("test_get_posts: PASO")

def test_create_post():
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {
        "title": "Test Post",
        "body": "This is a test",
        "userId": 1
    }
    response = requests.post(url, json=data)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 201
    assert response.json()["id"] is not None
    assert response.json()["userId"] == 1
    assert response.json()["title"] == "Test Post"
    assert response.json()["body"] == "This is a test"

    print("test_create_post: PASO")

def test_create_post_vacio():
    url = "https://jsonplaceholder.typicode.com/posts"
    # Caso límite: Payload vacío
    response = requests.post(url, json={})
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 201
    assert response.json()["id"] is not None
    print("test_create_post_vacio: PASO")

def test_update_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    data = {
        "id": 1,
        "title": "Updated Title",
        "body": "Updated Body",
        "userId": 1
    }
    response = requests.put(url, json=data)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"
    assert response.json()["body"] == "Updated Body"
    assert response.json()["userId"] == 1
    print("test_update_post: PASO")

def test_delete_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.delete(url)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code in [200, 204]
    print("test_delete_post: PASO")

def test_get_post_no_existente():
    url = "https://jsonplaceholder.typicode.com/posts/99999"
    response = requests.get(url)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 404
    print("test_get_post_no_existente: PASO")


# --- BLOQUE 2: PRUEBAS PARA COMMENTS ---

def test_get_comments():
    url = "https://jsonplaceholder.typicode.com/comments"
    response = requests.get(url)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 200
    assert len(response.json()) == 500
    assert "email" in response.json()[0]
    print("test_get_comments: PASO")

def test_create_comment():
    url = "https://jsonplaceholder.typicode.com/comments"
    data = {
        "postId": 1,
        "name": "Comentario Test",
        "email": "test@correo.com",
        "body": "Cuerpo del comentario"
    }
    response = requests.post(url, json=data)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 201
    assert response.json()["name"] == "Comentario Test"
    assert response.json()["email"] == "test@correo.com"
    assert response.json()["body"] == "Cuerpo del comentario"
    print("test_create_comment: PASO")

def test_create_comment_vacio():
    url = "https://jsonplaceholder.typicode.com/comments"
    response = requests.post(url, json={})
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 201
    print("test_create_comment_vacio: PASO")

def test_update_comment():
    url = "https://jsonplaceholder.typicode.com/comments/1"
    data = {
        "postId": 1,
        "name": "Nombre Editado",
        "email": "nuevo@correo.com",
        "body": "Texto editado"
    }
    response = requests.put(url, json=data)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 200
    assert response.json()["name"] == "Nombre Editado"
    assert response.json()["email"] == "nuevo@correo.com"
    assert response.json()["body"] == "Texto editado"
    print("test_update_comment: PASO")

def test_delete_comment():
    url = "https://jsonplaceholder.typicode.com/comments/1"
    response = requests.delete(url)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 200
    print("test_delete_comment: PASO")

def test_get_comment_no_existente():
    url = "https://jsonplaceholder.typicode.com/comments/99999"
    response = requests.get(url)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 404
    print("test_get_comment_no_existente: PASO")


# --- BLOQUE 3: PRUEBAS PARA ALBUMS ---

def test_get_albums():
    url = "https://jsonplaceholder.typicode.com/albums"
    response = requests.get(url)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 200
    assert len(response.json()) == 100
    assert "title" in response.json()[0]
    print("test_get_albums: PASO")

def test_create_album():
    url = "https://jsonplaceholder.typicode.com/albums"
    data = {
        "userId": 1,
        "title": "Nuevo Album Python"
    }
    response = requests.post(url, json=data)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 201
    assert response.json()["title"] == "Nuevo Album Python"
    print("test_create_album: PASO")

def test_create_album_vacio():
    url = "https://jsonplaceholder.typicode.com/albums"
    response = requests.post(url, json={})
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 201
    print("test_create_album_vacio: PASO")

def test_update_album():
    url = "https://jsonplaceholder.typicode.com/albums/1"
    data = {
        "userId": 1,
        "title": "Album Editado Python"
    }
    response = requests.put(url, json=data)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 200
    assert response.json()["title"] == "Album Editado Python"
    print("test_update_album: PASO")

def test_delete_album():
    url = "https://jsonplaceholder.typicode.com/albums/1"
    response = requests.delete(url)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 200
    print("test_delete_album: PASO")

def test_get_album_no_existente():
    url = "https://jsonplaceholder.typicode.com/albums/99999"
    response = requests.get(url)
    
    # Validaciones
    assert response.elapsed.total_seconds() < 2.0
    assert response.status_code == 404
    print("test_get_album_no_existente: PASO")


if __name__ == "__main__":
    print("--- Ejecutando Pruebas ---")
    # Ejecución secuencial de todas las pruebas
    test_get_posts()
    test_create_post()
    test_create_post_vacio()
    test_update_post()
    test_delete_post()
    test_get_post_no_existente()
    
    test_get_comments()
    test_create_comment()
    test_create_comment_vacio()
    test_update_comment()
    test_delete_comment()
    test_get_comment_no_existente()
    
    test_get_albums()
    test_create_album()
    test_create_album_vacio()
    test_update_album()
    test_delete_album()
    test_get_album_no_existente()
    print("--- Todas las pruebas finalizaron correctamente ---")