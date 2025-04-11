from flask import Blueprint

# Khai báo các Blueprint
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')
user_bp = Blueprint('user', __name__, url_prefix='/')

# Import các route từ các controller
from . import admin_Controller
from . import user_Controller

#
