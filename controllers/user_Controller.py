from flask import render_template, request, redirect, url_for, session, jsonify, flash
from functools import wraps
from . import user_bp
import datetime
import base64
from models.user import User
import smtplib
from email.mime.text import MIMEText
import datetime
import jwt

# Khóa bí mật cho JWT
SECRET_KEY = "314159265358979323846"

@staticmethod
def send_verification_email(user_id, fullname, recipient_email):
    try:
        # Bước 1: Mã hóa ID thành token
        expiration_time = datetime.datetime.now() + datetime.timedelta(minutes=15)
        payload = {
            'user_id': user_id,
            'exp': expiration_time.timestamp()
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')

        # Bước 2: Tạo nội dung email
        subject = "Xác thực tài khoản Food Store"
        html_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px;">
            <div style="max-width: 600px; margin: auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1);">
                <h2 style="color: #007bff;">Xác minh địa chỉ email của bạn</h2>
                <p>Xin chào <strong>{fullname}</strong>,</p>
                <p>Mã người dùng: <strong>{user_id}</strong></p>
                <p>Nhấn vào nút dưới đây để xác minh email của bạn:</p>
                <div style="text-align: center; margin: 20px;">
                    <a href="http://127.0.0.1:5000/forgotpassword?verify={token}" 
                       style="background-color: #007bff; color: white; padding: 12px 24px; border-radius: 5px; text-decoration: none;">
                        Xác minh ngay
                    </a>
                </div>
                <p style="font-size: 12px; color: #888;">Liên kết sẽ hết hạn sau 15 phút.</p>
            </div>
        </body>
        </html>
        """

        # Bước 3: Gửi email
        sender_email = "kariatnguyen+spam@gmail.com"
        sender_password = "vdfo ilek uknu dhuy"

        msg = MIMEText(html_body, 'html')
        msg['Subject'] = subject
        msg['From'] = sender_email
        msg['To'] = recipient_email

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, msg.as_string())

        print("Email xác thực đã được gửi thành công!")
        return True

    except Exception as e:
        print(f"Lỗi khi gửi email xác thực: {e}")
        return False

@staticmethod
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('LogUser') and session.get('LogIdUser'):
            return f(*args, **kwargs)
        return redirect(url_for("user.login"))  # Sửa đường dẫn redirect
    return decorated_function

# Trang chủ
@user_bp.route('/')
def index():
   type_product = User.fetch_all("SELECT * FROM `type_product` limit 10")
   total_cart_data = User.fetch_one(
      f"SELECT COUNT(Order_Status) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{session.get('LogIdUser')}'"
   )

   total_cart = total_cart_data['total_cart'] if total_cart_data else 0
   total_cart = 9 if total_cart >= 9 else total_cart

   products = User.fetch_all('''SELECT p.id, p.id_account, p.id_typeProduct, p.name_product, p.description, p.img, p.status, tp.name AS type_product
                              FROM 
                                 products p
                              JOIN 
                                 type_product tp ON p.id_typeProduct = tp.id
                              LIMIT 10''')
   return render_template("index.html", type_product=type_product, total_cart=total_cart, products=products)

# Login
@user_bp.route('/login', methods=['GET', 'POST'])
def login():
   if session.get('LogUser') and session.get('LogIdUser'): return redirect(url_for('user.index'))
   if request.method == 'POST':
      email = request.form.get('email')
      password = request.form.get('password')
      user = User.fetch_one(f"SELECT * FROM account WHERE email = '{email}' AND password = '{password}'")
      if user: 
         
         if user['type_account'] == 0: 
            session['LogAdmin'] = True
            session['LogIdAdmin'] = user['id']
            session['LogFullnameAdmin'] = user['fullname']
            return redirect(url_for("admin.index")) # Tài khoản admin
         else: 
            session['LogUser'] = True
            session['LogIdUser'] = user['id']
            session['LogFullname'] = user['fullname']
            return redirect(url_for("user.index")) # Tài khoản user
      else: 
         flash('Thông tin đăng nhập không chính xác', 'Warning_Error')
         return render_template('login.html')
   else: return render_template('login.html')
   
# register
@user_bp.route('/register', methods=['GET', 'POST'])
def register():
   if session.get('LogUser') and session.get('LogIdUser'): return redirect(url_for('user.index'))
   if request.method == 'POST':
      fullname = request.form.get('fullname')
      email = request.form.get('email')
      password = request.form.get('password')
      tel = request.form.get('tel')
      if User.fetch_one(f"SELECT * FROM account WHERE email = '{email}'"): 
         flash('Tài khoản đã tồn tại', 'Warning_Error')
         return render_template('login.html')
      else: 
         User.insert(f"""INSERT INTO account(fullname, email, password, img, phone_number, type_account) 
                              VALUES ('{fullname}', '{email}', '{password}', '', '{tel}', 1)""")
         return redirect(url_for('user.login'))  # Chuyển hướng về trang login
   return render_template("register.html")
   
# register
@user_bp.route('/forgotpassword', methods=['GET', 'POST'])
def forgotpassword():
   if session.get('LogUser') and session.get('LogIdUser'): return redirect(url_for('user.index'))
   if request.method == 'POST':
      email = request.form.get('email')
      user = User.fetch_one(f"SELECT * FROM account WHERE email = '{email}'")
      if user:
         try:
            send_verification_email(user_id=user['id'], fullname=user['fullname'], recipient_email=email)
            return redirect(url_for('user.index'))
         except Exception as e:
            print(f"Lỗi không xác định: {e}")
            flash('Lỗi gửi mail xác thực', 'Warning_Error')
            return render_template('login.html')
   if request.method == 'GET':
      authen = request.args.get('verify')
      if authen:
         try:
            decoded = jwt.decode(authen, SECRET_KEY, algorithms=["HS256"])
            user_id = decoded['user_id']
            exp = decoded['exp']
            if datetime.datetime.now().timestamp() > exp:
               flash("Token đã hết hạn. Vui lòng thử lại.", "Warning_Error")
               return render_template("forgotpassword.html")

            # Token hợp lệ => chuyển hướng sang trang đổi mật khẩu
            return render_template('resetpassword.html', user_id=user_id)

         except jwt.ExpiredSignatureError:
            flash("Token đã hết hạn. Vui lòng thử lại.", "Warning_Error")
         except jwt.InvalidTokenError:
            flash("Token không hợp lệ.", "Warning_Error")
         return render_template("login.html")
   return render_template("forgotpassword.html")


# register
@user_bp.route('/reset_password', methods=['GET', 'POST'])
def reset_password():
   if session.get('LogUser') and session.get('LogIdUser'): return redirect(url_for('user.index'))
   if request.method == 'POST':
      user_id = request.form.get('user_id')
      password = request.form.get('confirm_password')
      if User.update(f"UPDATE account SET password='{password}' where id='{user_id}'"):
         return render_template("login.html")
      else:
         flash("Token không hợp lệ.", "Warning_Error")
         return render_template("login.html")

# Logout
@user_bp.route('/logout')
def logout():
   # Xóa toàn bộ session
   session.clear()
   return redirect(url_for('user.index'))  # Chuyển hướng về trang chủ

# Products
@user_bp.route('/products')
def products():
   type_product = User.fetch_all("SELECT * FROM `type_product`")

   total_cart_data = User.fetch_one(
      f"SELECT COUNT(Order_Status) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{session.get('LogIdUser')}'"
   )

   total_cart = total_cart_data['total_cart'] if total_cart_data else 0
   total_cart = 9 if total_cart >= 9 else total_cart

   products = User.fetch_all('''SELECT p.id, p.id_account, p.id_typeProduct, p.name_product, p.description, p.img, p.status, tp.name AS type_product
                              FROM 
                                 products p
                              JOIN 
                                 type_product tp ON p.id_typeProduct = tp.id''')
   return render_template('fullproduct.html', type_product=type_product, total_cart=total_cart, products=products)


# Products
@user_bp.route('/contact')
def contact():
   total_cart_data = User.fetch_one(
      f"SELECT COUNT(Order_Status) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{session.get('LogIdUser')}'"
   )

   total_cart = total_cart_data['total_cart'] if total_cart_data else 0
   total_cart = 9 if total_cart >= 9 else total_cart

   return render_template('contact.html', total_cart=total_cart)

@user_bp.route('/addcart', methods=['GET'])
@login_required
def addcart():
    id_product = request.args.get('id', type=int)
    id_account = session.get('LogIdUser')

    if not id_product or not id_account:
        return redirect(url_for('user.products'))

    # Kiểm tra đã có trong giỏ chưa
    count = User.fetch_one(f"""
        SELECT COUNT(id) as count1 
        FROM bill 
        WHERE id_account = '{id_account}' 
        AND id_product = {id_product} 
        AND Order_Status = 'cart'
    """)

    # Nếu đã có → tăng số lượng
    if count and int(count["count1"]) >= 1:
        User.insert(f"""
            UPDATE bill 
            SET Quantity = Quantity + 1
            WHERE id_account = '{id_account}'
            AND id_product = {id_product}
            AND Order_Status = 'cart'
        """)
    else:
        # Nếu chưa có → thêm mới
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        fullname = session.get("LogFullname", "")
        code = f"ACC{id_account}_{now.replace(' ', '_')}"

        User.insert(f"""
            INSERT INTO bill(
                id_product, id_account, Quantity, code,
                Order_Status, sale_voucher, fullname,
                phone_number, address_detail, pay_method, create_day
            ) VALUES (
                '{id_product}', '{id_account}', 1, '{code}',
                'cart', '', '{fullname}',
                '', '', 'cash', '{now}'
            )
        """)

    return redirect(url_for("user.products"))

@user_bp.route('/delete-cart', methods=['GET'])
@login_required
def delete_cart():
    id_cart = request.args.get('id')
    id_account = session.get('LogIdUser')

    if not id_cart:
        return redirect(url_for('user.cart'))

    # Xóa sản phẩm chỉ thuộc về user đang login
    User.insert(f"""
        DELETE FROM bill 
        WHERE id = {id_cart} AND id_account = '{id_account}' AND Order_Status = 'cart'
    """)

    return redirect(url_for('user.cart'))


# Products
@user_bp.route('/search', methods=['GET'])
def search():
   type_product = request.args.get('id')
   type_products = User.fetch_all("SELECT * FROM `type_product` LIMIT 10")

   total_cart_data = User.fetch_one(
      f"SELECT COUNT(Order_Status) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{session.get('LogIdUser')}'"
   )

   total_cart = total_cart_data['total_cart'] if total_cart_data else 0
   total_cart = 9 if total_cart >= 9 else total_cart

   products = User.fetch_all(f"SELECT * FROM `products` WHERE id_typeProduct = {type_product}")
   return render_template("fullproduct.html" , type_product=type_products, total_cart=total_cart, products=products)

#search product by name with form
@user_bp.route('/search-name', methods=['POST'])
def search_name():
   search_query = request.form.get('search_query', '')
   type_products = User.fetch_all("SELECT * FROM `type_product` LIMIT 10")

   total_cart_data = User.fetch_one(
      f"SELECT COUNT(Order_Status) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{session.get('LogIdUser')}'"
   )

   total_cart = total_cart_data['total_cart'] if total_cart_data else 0
   total_cart = 9 if total_cart >= 9 else total_cart

   products = User.fetch_all(f"SELECT * FROM `products` WHERE name_product LIKE '%{search_query}%'")
   return render_template("fullproduct.html" , type_product=type_products, total_cart=total_cart, products=products)

# Products
@user_bp.route('/cart')
@login_required
def cart():
   total_cart_data = User.fetch_one(
      f"SELECT COUNT(Order_Status) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{session.get('LogIdUser')}'"
   )
   print(session.get('LogIdUser'))
   total_cart = total_cart_data['total_cart'] if total_cart_data else 0
   total_cart = 9 if total_cart >= 9 else total_cart
   cart = User.fetch_all(f"SELECT b.*, p.price, p.name_product, p.img FROM bill b JOIN products p ON b.id_product = p.id WHERE b.Order_Status = 'cart' AND b.id_account = '{session.get('LogIdUser')}'")
   
   if not cart: cart = []
   order_history = User.fetch_all(f"SELECT b.*, p.price, p.name_product, p.img FROM bill b JOIN products p ON b.id_product = p.id WHERE b.Order_Status <> 'cart' AND b.id_account = '{session.get('LogIdUser')}'")
   return render_template("cart.html", total_cart=total_cart, cart=cart, order_history=order_history)

@user_bp.route('/checkout', methods=['POST'])
@login_required
def Checkout():
   selected_idBill = request.form.getlist("selected[]")
   quantities = request.form.getlist("quantity[]")

   products = []
   for i, prod_id in enumerate(selected_idBill):
      try:
         quantity = int(quantities[i])
      except (ValueError, IndexError):
         quantity = 1
      products.append({
         "product_id": prod_id,
         "quantity": quantity
      })

   print("Sản phẩm đã chọn:", products)

   for i in products:
      User.update(f"UPDATE bill SET Quantity = {i['quantity']} WHERE id = {i['product_id']}")

   product_ids = [item['product_id'] for item in products]
   formatted_ids = f"({', '.join(product_ids)})"

   total_cart_data = User.fetch_one(
      f"SELECT COUNT(Order_Status) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{session.get('LogIdUser')}'"
   )
   total_cart = total_cart_data['total_cart'] if total_cart_data else 0
   total_cart = 9 if total_cart >= 9 else total_cart

   cart = User.fetch_all(
      f"""SELECT b.*, p.price, p.name_product, p.img 
         FROM bill b 
         JOIN products p ON b.id_product = p.id 
         WHERE b.Order_Status = 'cart' 
         AND b.id_account = '{session.get('LogIdUser')}' 
         AND b.id IN {formatted_ids}"""
   )

   voucher = User.fetch_all(f"""
      SELECT v.* 
      FROM voucher v
      JOIN account_to_voucher av ON v.id = av.id_voucher
      WHERE av.id_account = '{session.get('LogIdUser')}'
      AND v.status = 'Active'
      AND v.end_time >= NOW()
   """)

   if not cart: cart = []

   codeMethod = "Account:" + str(session.get('LogIdUser')) + "_ Datetime:" + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
   print(codeMethod)
   return render_template("checkout.html", total_cart=total_cart, cart=cart, voucher=voucher, codeMethod=codeMethod)

@user_bp.route('/buy-now')
@login_required
def buy_now():

    id_product = request.args.get("id")
    if not id_product:
        return redirect("/cart")

    id_account = session.get("LogIdUser")

    # 1. Kiểm tra sản phẩm đã nằm trong bill chưa
    bill_item = User.fetch_one(f"""
        SELECT * FROM bill 
        WHERE id_product = '{id_product}'
        AND id_account = '{id_account}'
        AND Order_Status = 'cart'
        LIMIT 1
    """)

    # 2. Nếu chưa có -> tạo mới
    if not bill_item:
        User.insert(f"""
            INSERT INTO bill (id_product, id_account, Quantity, Order_Status)
            VALUES ('{id_product}', '{id_account}', 1, 'cart')
        """)

        # lấy lại bill vừa tạo
        bill_item = User.fetch_one(f"""
            SELECT * FROM bill 
            WHERE id_product = '{id_product}'
            AND id_account = '{id_account}'
            AND Order_Status = 'cart'
            ORDER BY id DESC
            LIMIT 1
        """)

    else:
        # 3. Nếu đã có -> reset quantity về 1
        User.update(f"""
            UPDATE bill 
            SET Quantity = 1
            WHERE id = '{bill_item['id']}'
        """)

    # 4. Redirect sang checkout 1 sản phẩm duy nhất
    return redirect(f"/checkout-buy-now?id={bill_item['id']}")

@user_bp.route('/checkout-buy-now')
@login_required
def checkout_buy_now():

    bill_id = request.args.get("id")
    id_account = session.get("LogIdUser")

    # đếm item trong giỏ để hiển thị trên navbar
    total_cart_data = User.fetch_one(
        f"SELECT COUNT(*) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{id_account}'"
    )

    total_cart = total_cart_data['total_cart'] if total_cart_data else 0
    total_cart = 9 if total_cart >= 9 else total_cart

    # lấy sản phẩm duy nhất để checkout
    cart = User.fetch_all(f"""
        SELECT b.*, p.price, p.name_product, p.img
        FROM bill b
        JOIN products p ON b.id_product = p.id
        WHERE b.id = '{bill_id}'
        AND b.id_account = '{id_account}'
    """)

    # lấy danh sách voucher
    voucher = User.fetch_all(f"""
        SELECT v.*
        FROM voucher v
        JOIN account_to_voucher av ON v.id = av.id_voucher
        WHERE av.id_account = '{id_account}'
        AND v.status = 'Active'
        AND v.end_time >= NOW()
    """)

    codeMethod = "Account:" + str(id_account) + "_ Datetime:" + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return render_template("checkout.html", 
                           total_cart=total_cart, 
                           cart=cart, 
                           voucher=voucher, 
                           codeMethod=codeMethod)


# Checkout
@user_bp.route('/voucher')
@login_required
def voucher():
   total_cart_data = User.fetch_one(
      f"SELECT COUNT(Order_Status) AS total_cart FROM bill WHERE Order_Status='cart' AND id_account='{session.get('LogIdUser')}'"
   )
   print(session.get('LogIdUser'))
   total_cart = total_cart_data['total_cart'] if total_cart_data else 0
   total_cart = 9 if total_cart >= 9 else total_cart
   cart = User.fetch_all(f"SELECT b.*, p.price, p.name_product FROM bill b JOIN products p ON b.id_product = p.id WHERE b.Order_Status = 'cart' AND b.id_account = '{session.get('LogIdUser')}'")
   voucher = User.fetch_all(f'''SELECT v.* FROM voucher v WHERE v.status = 'Active' AND v.end_time >= NOW()
                                 AND NOT EXISTS (SELECT 1 FROM account_to_voucher av WHERE av.id_voucher = v.id AND av.id_account = '{session.get('LogIdUser')}'
                                 );
                                 ''')
   voucher1 = User.fetch_all(f'''SELECT v.* FROM voucher v
                                JOIN account_to_voucher av ON v.id = av.id_voucher
                                WHERE av.id_account = '{session.get('LogIdUser')}' AND v.status = 'Active' AND v.end_time >= NOW();''')
   if not cart: cart = []
   return render_template("list_voucher.html", total_cart=total_cart, cart=cart, voucher=voucher, voucher1=voucher1)

@user_bp.route('/add-voucher')
@login_required
def add_voucher():
   User.insert(f"INSERT INTO account_to_voucher(id_account, id_voucher) VALUES ('{session.get('LogIdUser')}', '{request.args.get('id')}')")
   return redirect(url_for('user.voucher'))

@user_bp.route('/voucher-remove')
@login_required
def remove_voucher():
   User.insert(f"DELETE FROM account_to_voucher WHERE id = '{request.args.get('id')}'")
   return redirect(url_for('user.voucher'))

@user_bp.route('/confirm-order', methods=['POST'])
@login_required
def confirm_order():
   id_bill = request.form.getlist('id_Bill[]') #['1', '2', '3', '4', '5', '6']
   codeMethod = request.form.get('codeMethod')
   fullname = request.form.get('fullname')
   address = request.form.get('address')
   phone = request.form.get('phone')
   paymethod = request.form.get('paymethod')
   voucher = request.form.get('selt_voucher')
   for i in id_bill:
      User.update(f'''UPDATE bill
                        SET 
                           code = '{codeMethod}',
                           Order_Status = 'pickup',
                           sale_voucher = '{voucher}',
                           fullname = N'{fullname}',
                           phone_number = '{phone}',
                           address_detail = '{address}',
                           pay_method = '{paymethod}'
                        WHERE 
                           id = {i};''')
   return render_template('order_success.html')