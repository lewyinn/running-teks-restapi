from app.services.jwt_service import generate_jwt_token

STATIC_USERNAME = "admin"
STATIC_PASSWORD = "password"

def login_user(payload):
    username = payload.get('username')
    password = payload.get('password')

    if username == STATIC_USERNAME and password == STATIC_PASSWORD:
        token = generate_jwt_token(username)

        return {
            "status": "success",
            "message": "Login berhasil",
            "data": {
                "username": username,
                "access_token": token,
                "token_type": "Bearer",
                "expires_in": 86400
            }
        }, 200

    return {
        "status": "error",
        "message": "Username atau password salah"
    }, 401
