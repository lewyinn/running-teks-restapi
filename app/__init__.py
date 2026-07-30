from flask import Flask, jsonify, request
from flask_restx import Api
from flask_cors import CORS
from app.config import Config

authorizations = {
    'Bearer': {
        'type': 'apiKey',
        'in': 'header',
        'name': 'Authorization',
        'description': "Masukkan JWT Token dengan format: <b>Bearer &lt;JWT_TOKEN&gt;</b>"
    }
}

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app, resources={r"/*": {"origins": "*"}})

    api = Api(
        app,
        version='1.0.0',
        title='Running Text & Auth API Documentation',
        description='API documentation for Running Text & User Authentication System',
        doc='/docs',
        authorizations=authorizations,
        security='Bearer'
    )

    # Register Namespaces
    from app.routes.auth import ns_auth
    from app.routes.running_text import ns_running_text

    api.add_namespace(ns_auth)
    api.add_namespace(ns_running_text)

    # Root swagger.json endpoints
    @app.route('/swagger.json')
    @app.route('/api/v1/swagger.json')
    def swagger_json():
        return jsonify(api.__schema__)

    @app.route('/')
    def index():
        return f"<h3>Running Text REST API</h3><p>Swagger UI Docs: <a href='/docs'>/docs</a></p><p>Swagger Spec: <a href='/swagger.json'>http://{request.host}/swagger.json</a></p>"

    return app
