import sender_stand_request
import data

def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body

def negative_assert_symbol(first_name,expected_message):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    print("\n--- TEST ---")
    print("BODY ENVIADO:", user_body)
    print("STATUS:", user_response.status_code)
    print("RESPUESTA:", user_response.json())
    assert user_response.json()['code']==400
    assert user_response.json()['message']== expected_message


def test_create_user_1_letter_in_first_name_get_error_response():
    negative_assert_symbol('A','Has introducido un nombre de usuario no válido. El nombre solo puede '
 'contener letras del alfabeto latino, la longitud debe ser de 2 a 15 '
 'caracteres.')
def test_create_user_16_letter_in_first_name_get_error_response():
    negative_assert_symbol('Aaaaaaaaaaaaaaaa', 'Has introducido un nombre de usuario no válido. El nombre solo puede '
 'contener letras del alfabeto latino, la longitud debe ser de 2 a 15 '
 'caracteres.')
def test_create_user_space_in_first_name_get_error_response():
    negative_assert_symbol('A Aaa', 'Has introducido un nombre de usuario no válido. El nombre solo puede '
 'contener letras del alfabeto latino, la longitud debe ser de 2 a 15 '
 'caracteres.')
def test_create_user_special_characters_in_first_name_get_error_response():
    negative_assert_symbol('№%@', 'Has introducido un nombre de usuario no válido. El nombre solo puede '
 'contener letras del alfabeto latino, la longitud debe ser de 2 a 15 '
 'caracteres.')
def test_create_user_numbers_in_first_name_get_error_response():
        negative_assert_symbol('123', 'Has introducido un nombre de usuario no válido. El nombre solo puede '
 'contener letras del alfabeto latino, la longitud debe ser de 2 a 15 '
 'caracteres.')
def test_create_user_absent_answer_in_first_name_get_error_response():
    negative_assert_symbol('', 'No se han aprobado todos los parámetros requeridos')

def test_create_user_no_first_name_get_error_response():
    current_body = data.user_body.copy()
    current_body["firstName"] = None
    print(current_body)
    response = sender_stand_request.post_new_user(current_body)
    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "No se han aprobado todos los parámetros requeridos"

def test_create_user_number_type_first_name_get_error_response():
    current_body = data.user_body.copy()
    current_body["firstName"] = 12
    print(current_body)
    response = sender_stand_request.post_new_user(current_body)
    print(response.status_code)
    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "Has introducido un nombre de usuario no válido. El nombre solo puede contener letras del alfabeto latino, la longitud debe ser de 2 a 15 caracteres."