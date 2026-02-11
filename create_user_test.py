import sender_stand_request
import data

def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body

def possitive_assert(first_name):

    user_body = get_user_body(first_name)
    print(user_body)
    user_response = sender_stand_request.post_new_user(user_body)
    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""

    users_table_response = sender_stand_request.get_users_table()
    print(users_table_response.text)
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
           + user_body["address"] + ",,," + user_response.json()["authToken"]
    print(str_user)
    print(user_response.status_code)
    print(user_response.text)
    assert users_table_response.text.count(str_user) == 1

def test_create_user_15_letter_in_first_name_get_success_response():
    possitive_assert('Aaaaaaaaaaaaaaa')
    print()
    user_body = get_user_body("Aaaaaaaaaaaaaaa")

test_create_user_15_letter_in_first_name_get_success_response()

