import mysql.connector

try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='thor9027',
        database='bank_management'
    )
    cursor = conn.cursor()
    
    cursor.execute('SELECT COUNT(*) FROM Customer')
    count = cursor.fetchone()[0]
    print('Customer rows:', count)
    
    cursor.execute('SELECT COUNT(*) FROM Employee')
    count = cursor.fetchone()[0]
    print('Employee rows:', count)

    if count > 0:
        cursor.execute('SELECT Emp_ID, Name, Password FROM Employee')
        for row in cursor.fetchall():
            print(row)

    conn.close()
    print('DONE')

except Exception as e:
    print('ERROR:', e)