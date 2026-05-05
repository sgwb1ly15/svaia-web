import os
from flask import Flask
from controllers.app_controllers import app_bp
from controllers.auth_controller import auth_bp

app = Flask(__name__, static_folder="frontend/static", template_folder="frontend/templates")
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "clave_super_secreta_p5")

app.register_blueprint(app_bp)
app.register_blueprint(auth_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
