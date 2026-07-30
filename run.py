import os
import logging
from app import create_app
from app.config import Config

logging.getLogger('werkzeug').setLevel(logging.ERROR)

app = create_app()

if __name__ == '__main__':
    if os.environ.get('WERKZEUG_RUN_MAIN') == 'true' or not Config.DEBUG:
        print(f"\nServer running at http://localhost:{Config.PORT}")
        print(f"Swagger Docs: http://localhost:{Config.PORT}/docs\n")

    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)