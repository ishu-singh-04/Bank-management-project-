import mysql.connector
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='thor9027'
    )
    print("Connection successful")
    cursor = conn.cursor()
    cursor.execute("SHOW DATABASES")
    for db in cursor:
        print(db)
    conn.close()
except Exception as e:
    print(f"Error: {e}")
