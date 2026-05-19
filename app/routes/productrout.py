from flask import Blueprint
from app.controllers.auth import r
from app.controllers.productctrl import ProductController
class ProductRoutes:
    def __init__(self):
        self.bp = Blueprint('product',__name__)
        self.controller = ProductController()
    
    def register(self):
        self.bp.route('/login',methods=['GET','POST'])(
            self.controller.login
        )
        self.bp.route('/register',methods=['GET','POST'])(
            self.controller.register
        )
        return self.bp
        