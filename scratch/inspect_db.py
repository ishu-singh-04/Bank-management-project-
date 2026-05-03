import mysql.connector

try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='thor9027',
        database='bank_management'
    )
    cursor = conn.cursor()
    
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    
    for (table_name,) in tables:
        print(f"\nTable: {table_name}")
        cursor.execute(f"DESCRIBE {table_name}")
        columns = cursor.fetchall()
        for col in columns:
            print(col)
            
    conn.close()
except Exception as e:
    print('ERROR:', e)
