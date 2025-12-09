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
        return redirect(url_for("admin.login"))  # Sửa đường dẫn redirect
    return decorated_function

@admin_bp.route('/login')
def login():
    return render_template("login.html")

@admin_bp.route('/')
@login_required
def index():
    total_product = User.fetch_one("SELECT COUNT(id) AS total_product FROM products")
    total_cart = User.fetch_one("SELECT COUNT(id) AS total_cart FROM bill WHERE Order_Status <> 'cart'")
    total_voucher = User.fetch_one("SELECT COUNT(id) AS total_voucher FROM voucher")
    dataToMonth = User.fetch_all(f'''
                                SELECT 
                                    DATE_FORMAT(b.create_day, '%Y-%m') AS month,
                                    SUM(p.price * b.Quantity - CAST(b.sale_voucher AS SIGNED)) AS total_revenue
                                FROM 
                                    bill b
                                JOIN 
                                    products p ON b.id_product = p.id
                                WHERE 
                                    b.Order_Status <> 'cart'
                                    AND YEAR(b.create_day) = {datetime.datetime.now().year}
                                GROUP BY 
                                    DATE_FORMAT(b.create_day, '%Y-%m')
                                ORDER BY 
                                    month ASC;
                                 ''')
    monthly_revenue = [0] * 12
    for item in dataToMonth:
        month_str = item['month']  # ví dụ: "2025-03"
        month_index = datetime.datetime.strptime(month_str, "%Y-%m").month - 1  # Chuyển thành index từ 0–11
        monthly_revenue[month_index] = item['total_revenue']

    # Truyền dữ liệu sang template
    print(monthly_revenue)
    status_bill = User.fetch_all(f'''
                                SELECT 
                                    Order_Status,
                                    COUNT(*) AS total_orders
                                FROM 
                                    bill
                                WHERE YEAR(create_day) = {datetime.datetime.now().year} and Order_Status <> 'cart'    
                                GROUP BY 
                                    Order_Status;
                                 ''')
    status_labels = {
        'depend': 'Chờ Duyệt',
        'pickup': 'Đang lấy hàng',
        'shipping': 'Đang giao',
        'cancelled': 'Đã hủy',
        'completed': 'Đã giao xong'
    }

    # Khởi tạo dictionary với giá trị mặc định = 0
    order_counts = {status: 0 for status in status_labels}

    # Gán dữ liệu từ DB vào dictionary
    for item in status_bill:
        status = item['Order_Status']
        if status in order_counts:
            order_counts[status] = item['total_orders']

    # Tạo dữ liệu gọn cho JS
    labels = list(status_labels.values())  # ["Đã đặt", "Đang lấy hàng",...]
    data = [order_counts[key] for key in status_labels]  # [1, 5, 0, 0, 0]
    order_stats = {
        "placed": order_counts.get("depend", 0),
        "delivering": order_counts.get("shipping", 0),
        "canceled": order_counts.get("cancelled", 0)
    }

    return render_template('admin/index.html', total_product=total_product, total_cart=total_cart, total_voucher=total_voucher, monthly_revenue=monthly_revenue, labels=labels, data=data, order_stats=order_stats)

@admin_bp.route('/deletevoucher', methods=['GET'])
@login_required
def delete_voucher():
    voucher_id = request.args.get('id')

    # Nếu không có id thì quay lại danh sách
    if not voucher_id:
        return redirect(url_for('admin.voucher'))

    # Xóa ở bảng voucher
    User.insert(f"DELETE FROM voucher WHERE id = {voucher_id}")

    # Nếu có bảng liên kết (account_to_voucher), xóa luôn để tránh lỗi FK
    User.insert(f"DELETE FROM account_to_voucher WHERE id_voucher = {voucher_id}")

    return redirect(url_for('admin.voucher'))

@admin_bp.route('/dashboard')
@login_required
def dashboard():
    return redirect(url_for("admin.index"))

@admin_bp.route('/products')
@login_required
def products():
    data_product = User.fetch_all("SELECT * FROM products")
    data_typeproduct = User.fetch_all("SELECT * FROM type_product")
    return render_template('admin/product.html', data_product=data_product, data_typeproduct=data_typeproduct)

@admin_bp.route('/products/edit-status', methods = ['GET'])
@login_required
def productseditstatus():
    id = request.args.get('id')
    product_id = User.fetch_one(f"SELECT * FROM products WHERE id = {id}")
    new_status = 'Active' if product_id['status'] == 'Depend' else 'Depend'
    User.update(f"UPDATE products SET status = '{new_status}' WHERE id = {id}")
    return redirect(url_for('admin.products'))

@admin_bp.route('/products/delete', methods = ['GET'])
@login_required
def productsdelete():
    id = request.args.get('id')
    User.update(f'''DELETE FROM products WHERE id = {id}''')
    return redirect(url_for('admin.products'))

@admin_bp.route('/products/add', methods=['POST'])
@login_required
def productsadd():
    name_product = request.form.get('name_product')
    gia = request.form.get('gia')
    type_product = request.form.get('type_product')
    mota = request.form.get('mota')
    img = request.form.get('img')
    User.insert(f'''INSERT INTO products (id_account, id_typeProduct, name_product, price, description, img, status)
                    VALUES (1, {type_product}, '{name_product}', '{gia}', '{mota}', '{img}', 'Active');
                 ''')
    return redirect(url_for('admin.products'))

@admin_bp.route('/products/update', methods=['POST'])
@login_required
def productsupdate():
    edit_id = request.form.get('edit_id')
    name_product = request.form.get('name_product')
    gia = request.form.get('gia')
    type_product = request.form.get('type_product')
    mota = request.form.get('mota')
    img = request.form.get('img')
    User.insert(f'''UPDATE products
                    SET id_typeProduct = {type_product},
                        name_product = '{name_product}',
                        price = '{gia}',
                        description = '{mota}',
                        img = '{img}'
                    WHERE id = {edit_id};
                 ''')
    return redirect(url_for('admin.products'))

@admin_bp.route('/cart')
@login_required
def cart():
    data = User.fetch_all(f'''
                            SELECT 
                                COUNT(b.id) AS total_orderproduct,
                                GROUP_CONCAT(b.id) AS bill_ids,
                                b.fullname,
                                b.phone_number,
                                b.address_detail,
                                b.pay_method,
                                b.Order_Status,
                                b.code,
                                b.create_day,
                                SUM(p.price * b.Quantity) AS total_price,
                                MAX(CAST(b.sale_voucher AS SIGNED)) AS one_time_voucher,
                                SUM(p.price * b.Quantity) - MAX(CAST(b.sale_voucher AS SIGNED)) AS final_total
                            FROM 
                                bill b
                            JOIN 
                                products p ON b.id_product = p.id
                            WHERE 
                                b.Order_Status <> 'cart' -- hoặc thay bằng trạng thái bạn cần
                            GROUP BY 
                                b.fullname, b.phone_number, b.address_detail, b.pay_method;
                            ''')
    return render_template('admin/cart.html', data=data)

# Order product information
@admin_bp.route('/informationOrder_Product', methods = ['POST'])
def informationOrder_Product():
    data = request.get_json()
    bill_ids = data.get('bill_ids', '')
    id_list = [int(id.strip()) for id in bill_ids.split(',') if id.strip().isdigit()]
    
    ids_string = ','.join(str(i) for i in id_list)
    query = f'''SELECT bd.quantity, p.price, p.name_product
                FROM bill bd
                JOIN products p ON bd.id_product = p.id
                WHERE bd.id IN ({ids_string})'''
    orders = User.fetch_all(query)
    return jsonify(orders)

@admin_bp.route('/edit-status', methods=['GET'])
@login_required
def edit_status():
    id_list = [int(i) for i in request.args.get('id').split(',')]
    status = request.args.get('status')
    if status == 'depend':
        status = 'pickup'
    elif status == 'pickup':
        status = 'shipping'
    elif status == 'cancel':
        status = 'cancel'
    else:
        status = 'received'
    User.update(f"UPDATE bill SET Order_Status = '{status}' WHERE id in {tuple(id_list)}")
    return redirect(url_for('admin.cart'))

@admin_bp.route('/type-product')
@login_required
def type_product():
    list_type = User.fetch_all("SELECT * FROM `type_product`")
    return render_template('admin/type_product.html', list_type=list_type)

@admin_bp.route('/add-type', methods=['POST'])
@login_required
def update_type():
    name = request.form.get('name')
    status = request.form.get('status')
    User.insert(f"INSERT INTO type_product(name, status) VALUES ('{name}', '{status}')")
    return redirect(url_for('admin.type_product'))

@admin_bp.route('/edit-type', methods=['POST'])
@login_required
def edit_type():
    name = request.form.get('name')
    status = request.form.get('status')
    id = request.form.get('id')
    User.insert(f"UPDATE `type_product` SET `name` = '{name}', `status` = '{status}' WHERE id = {id};")
    return redirect(url_for('admin.type_product'))

@admin_bp.route('/delete-type', methods=['GET'])
@login_required
def delete_type():
    id = request.args.get('id')
    User.update(f"DELETE FROM `type_product` WHERE `type_product`.`id` = {id}")
    return redirect(url_for('admin.type_product'))

@admin_bp.route('/voucher')
@login_required
def voucher():
    voucher = User.fetch_all("SELECT * FROM `voucher`")
    return render_template('admin/voucher.html', voucher=voucher)

@admin_bp.route('/update-voucher', methods=['POST'])
@login_required
def update_voucher():
    voucher_id = request.form.get('voucherId').strip()
    name = request.form.get('voucherName').strip()
    discount = request.form.get('voucherDiscount').strip()
    start = request.form.get('voucherStart').strip()
    end = request.form.get('voucherEnd').strip()
    desc = request.form.get('voucherDesc').strip()
    image = request.form.get('voucherImage').strip()

    print(f"Voucher ID: {voucher_id}, Name: {name}, Discount: {discount}, Start: {start}, End: {end}, Desc: {desc}, Image: {image}")

    status = 'Active'

    # Insert
    if voucher_id == "":
        sql = f"""
            INSERT INTO voucher(name, sale, start_time, end_time, status, descrip, img)
            VALUES ('{name}', '{discount}', '{start}', '{end}', '{status}', '{desc}', '{image}');
        """
        User.fetch_all(sql)
    else:
        # Update
        sql = f"""
            UPDATE voucher
            SET 
                name = '{name}',
                sale = '{discount}',
                start_time = '{start}',
                end_time = '{end}',
                status = '{status}',
                descrip = '{desc}',
                img = '{image}'
            WHERE id = {voucher_id};
        """
        User.update(sql)

    return redirect("/admin/voucher")

