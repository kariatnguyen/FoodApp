from models.connectMySql import MySQLConnection
# from connectMySql import MySQLConnection

class User:
    @staticmethod
    def fetch_one(query):
        try:
            conn = MySQLConnection().connect()
            if conn is None:raise ConnectionError("Không thể kết nối đến cơ sở dữ liệu.")
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query)
            result = cursor.fetchone()  # Lấy một bản ghi
            conn.close()
            return result
        except ConnectionError as ce:
            print(f"Lỗi kết nối CSDL: {ce}")
            return None
        except AttributeError as ae:
            print(f"Lỗi thuộc tính (có thể do con trỏ hoặc kết nối bị None): {ae}")
            return None
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
            return None

    @staticmethod
    def fetch_all(query):
        try:
            conn = MySQLConnection().connect()
            if conn is None: raise ConnectionError("Không thể kết nối đến cơ sở dữ liệu.")
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query)
            result = cursor.fetchall()  # Lấy tất cả bản ghi
            conn.close()
            return result
        except ConnectionError as ce:
            print(f"Lỗi kết nối CSDL: {ce}")
            return None
        except AttributeError as ae:
            print(f"Lỗi thuộc tính (có thể do con trỏ hoặc kết nối bị None): {ae}")
            return None
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
            return None
        
    @staticmethod
    def insert(query):
        try:
            conn = MySQLConnection().connect()
            if conn is None: raise ConnectionError("Không thể kết nối đến cơ sở dữ liệu.")
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query)
            conn.commit()
            conn.close()
            return True
        except ConnectionError as ce:
            print(f"Lỗi kết nối CSDL: {ce}")
            return None
        except AttributeError as ae:
            print(f"Lỗi thuộc tính (có thể do con trỏ hoặc kết nối bị None): {ae}")
            return None
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
            return None

    @staticmethod
    def update(query):
        try:
            conn = MySQLConnection().connect()
            if conn is None: raise ConnectionError("Không thể kết nối đến cơ sở dữ liệu.")
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query)
            conn.commit()
            conn.close()
            return True
        except ConnectionError as ce:
            print(f"Lỗi kết nối CSDL: {ce}")
            return None
        except AttributeError as ae:
            print(f"Lỗi thuộc tính (có thể do con trỏ hoặc kết nối bị None): {ae}")
            return None
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
            return None
    
'''
email = 'a@gmail.com'
password = 'pass123'
print(User.fetch_one(f"SELECT * FROM account WHERE email = '{email}' AND password = '{password}'"))
'''
