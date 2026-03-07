from requests import request

url = 'http://localhost:8000/users/token/refresh/'

access_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzcyODcyMzY5LCJpYXQiOjE3NzI4NzIwNjksImp0aSI6IjI2NWZjODFlNDM2ZDQzZGNiMGM3NjkwYzM5MTZlMTU3IiwidXNlcl9pZCI6IjMifQ.E5k9RFp-baWBWoRzEZIETgROmxs-zPPy5ODPCLKKsgY"
refresh_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Mjk1ODQ2OSwiaWF0IjoxNzcyODcyMDY5LCJqdGkiOiIzY2E0ZWI0YzBlY2U0OGE4OTYwODQwM2ExMzY2ZDQ1ZiIsInVzZXJfaWQiOiIzIn0.-2WZcIDJax3WqqQNTjNrpmRepH3mZXO8Tc2bYL3JrNM"

headers = {
    "Authorization": f"Bearer {access_token}"
}

data = {
    # "username": "testUser",
    # "email": "testUserEmail@yandex.ru",
    # "password": "testUserPassword",
    # "first_name": "testUserFirstName",
    # "last_name": "testUserLastName"
    "refresh": refresh_token
}

response = request(method='post', url=url, json=data)

print(response.text)
