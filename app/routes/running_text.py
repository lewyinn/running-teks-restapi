from flask import request
from flask_restx import Namespace, Resource, fields
from app.services.running_text_service import process_running_text
from app.services.jwt_service import decode_jwt_token

ns_running_text = Namespace('Running Text', description='Running Text Endpoints', path='/api/v1/running-text')

running_text_payload_model = ns_running_text.model('RunningTextPayload', {
    'data': fields.String(required=True, example='HELLO')
})

@ns_running_text.route('')
class RunningTextResource(Resource):
    @ns_running_text.doc(
        'post_running_text',
        security='Bearer'
    )
    @ns_running_text.expect(running_text_payload_model, validate=True)
    def post(self):
        """Send running text & publish to MQTT local"""
        auth_header = request.headers.get('Authorization')
        auth_mode = "public"

        if auth_header:
            parts = auth_header.split()
            if len(parts) == 2 and parts[0].lower() == 'bearer':
                token = parts[1]
                payload = decode_jwt_token(token)
                if not payload:
                    return {
                        "status": "Error",
                        "message": "Token JWT tidak valid atau sudah kadaluarsa"
                    }, 401
                auth_mode = f"jwt (user: {payload.get('sub')})"
            else:
                return {
                    "status": "Error",
                    "message": "Format header Authorization harus: Bearer <token>"
                }, 401

        req_data = ns_running_text.payload
        text_content = req_data.get('data', 'HELLO')

        result = process_running_text(text_content, auth_mode)
        return result, 200
