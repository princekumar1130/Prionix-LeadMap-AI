from flask import Flask
from config import Config
from database.db import db

from routes.search_routes import search_bp
from routes.business_routes import business_bp
from routes.ai_routes import ai_bp
from routes.dashboard_routes import dashboard_bp


app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()


app.register_blueprint(search_bp)

app.register_blueprint(business_bp)

app.register_blueprint(ai_bp)
app.register_blueprint(
    dashboard_bp
)


if __name__ == "__main__":
    app.run(debug=True)