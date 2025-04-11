import mysql.connector

class MySQLConnection:
    def __init__(self):
        self.host = "localhost"  # Địa chỉ máy chủ MySQL
        self.user = "root"       # Tên người dùng MySQL
        self.password = ""       # Mật khẩu MySQL
        self.database = "appfood"  # Tên database

    def connect(self):
        try:
            conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            return conn        
        except mysql.connector.Error as err:
            print(f"Lỗi kết nối MySQL: {err}")
            return None
if __name__ == "__main__":
    mysql_connection = MySQLConnection()
    conn = mysql_connection.connect()
    if conn:
        print("Kết nối thành công!")
        conn.close