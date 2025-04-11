from flask import render_template, request, redirect, url_for, session, jsonify, flash
from functools import wraps
from . import admin_bp
import datetime
import base64
from models.user import User
import smtplib
from email.mime.text import MIMEText
import datetime
import jwt

@staticmethod
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('LogAdmin') and session.get('LogIdAdmin'):
            return f(*args, **kwargs)
        return redirect(url_for("user.login"))  # Sửa đường dẫn redirect
    return decorated_function

@admin_bp.route('/')
@login_required
def index():
    return render_template('admin/index.html')

@admin_bp.route('/products')
@login_required
def products():
    return render_template('admin/product.html')

@admin_bp.route('/cart')
@login_required
def cart():
    return render_template('admin/cart.html')

@admin_bp.route('/type-product')
@login_required
def type_product():
    return render_template('admin/type_product.html')

@admin_bp.route('/voucher')
@login_required
def voucher():
    return render_template('admin/voucher.html')