from flask import Flask
from routes.main import main
from routes.shop import shop_bp
from routes.contact import contact_bp
app = Flask(__name__)

#Uso de blueprints para mejores practicas y hacerlo mas escalable
app.register_blueprint(main)
app.register_blueprint(shop_bp)
app.register_blueprint(contact_bp)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
