from flask import Flask
from controllers import admin_bp, user_bp# Import các Blueprint
from datetime import timedelta

app = Flask(__name__)
app.secret_key = '123456789'
# Thiết lập thời gian tồn tại của session
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=30)  # Session hết hạn sau 30 phút

# Đăng ký Blueprint
app.register_blueprint(admin_bp)
app.register_blueprint(user_bp)

if __name__ == '__main__':
    app.run(debug=True)
     