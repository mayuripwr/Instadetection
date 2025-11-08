import mysql.connector

MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'
MYSQL_PASSWORD = 'root'  # or 'root' if you set it
MYSQL_DB = 'insta_detection'

try:
    conn = mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )
    if conn.is_connected():
        print("✅ Successfully connected to MySQL database!")
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES;")
        print("Tables in database:", cursor.fetchall())
    else:
        print("❌ Connection failed.")
except mysql.connector.Error as err:
    print("⚠️ Error:", err)
finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()
