from flask_restx import Namespace, Resource, fields
from app.services.auth_service import login_user

ns_auth = Namespace('Auth', description='Authentication Endpoints', path='/api/v1/auth')

login_request_model = ns_auth.model('LoginRequest', {
    'username': fields.String(required=True, description='Username', example='admin'),
    'password': fields.String(required=True, description='Password', example='password')
})

login_data_model = ns_auth.model('LoginData', {
    'username': fields.String(description='Username', example='admin'),
    'access_token': fields.String(description='JWT Access Token', example='eyJhbGciOiJIUzI1...'),
    'token_type': fields.String(description='Token Type', example='Bearer'),
    'expires_in': fields.Integer(description='Duration in seconds', example=86400)
})

login_response_model = ns_auth.model('LoginResponse', {
    'status': fields.String(example='success'),
    'message': fields.String(example='Login berhasil'),
    'data': fields.Nested(login_data_model)
})

@ns_auth.route('/login')
class LoginResource(Resource):
    @ns_auth.doc('user_login', description='User login to generate access token')
    @ns_auth.expect(login_request_model, validate=True)
    @ns_auth.response(200, 'Success', login_response_model)
    @ns_auth.response(401, 'Unauthorized - Invalid credentials')
    def post(self):
        """User login to generate access token"""
        return login_user(ns_auth.payload)
