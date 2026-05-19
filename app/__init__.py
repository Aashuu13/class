from flask import Flask
from app.routes.auth import AuthRoutes
def create_app():
    app = Flask(__name__)
    auth_routes = AuthRoutes()
    app.register_blueprint(auth_routes.register(    ))
    #if no routes found
    @app.errorhandler(404)
    def page_not_found(e):
        return "page not found ", 404
    return app