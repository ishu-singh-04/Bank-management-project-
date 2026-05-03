import mysql.connector
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='thor9027',
        database='bank_management'
    )
    print("Connected to bank_management")
    cursor = conn.cursor()
    cursor.execute("SHOW TABLES")
    print("Tables:")
    for table in cursor:
        print(table)
    conn.close()
except Exception as e:
    print(f"Error: {e}")
