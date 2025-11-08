from flask import Flask
from app.routes import configure_routes
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
configure_routes(app)

if __name__ == "__main__":
    app.run(port=5002, debug=True)