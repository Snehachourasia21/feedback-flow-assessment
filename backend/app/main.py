import os
from flask import Flask
from flask_cors import CORS
from app.database import engine, Base
from app.routes import api_bp
import structlog

# Setup structlog for observability
structlog.configure(
    processors=[
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ]
)

app = Flask(__name__)
# Enable CORS for the frontend origin
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Create DB tables
Base.metadata.create_all(bind=engine)

app.register_blueprint(api_bp)

if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(debug=True, port=port)
