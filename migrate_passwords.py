import mysql.connector
import bcrypt

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='thor9027',
    database='bank_management'
)

read = conn.cursor()
write = conn.cursor()

read.execute('SELECT Cust_ID, Password FROM Customer')
customers = read.fetchall()
print(f'Customers: {len(customers)} found')

for cust_id, pwd in customers:
    hashed = bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()
    write.execute('UPDATE Customer SET Password=%s WHERE Cust_ID=%s', (hashed, cust_id))
    print(f'  Customer {cust_id} done')

read.execute('SELECT Emp_ID, Password FROM Employee')
employees = read.fetchall()
print(f'Employees: {len(employees)} found')

for emp_id, pwd in employees:
    hashed = bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()
    write.execute('UPDATE Employee SET Password=%s WHERE Emp_ID=%s', (hashed, emp_id))
    print(f'  Employee {emp_id} done')

conn.commit()
read.close()
write.close()
conn.close()
print('\nDone! Login:')
print('Customer password: pass123')
print('Employee password: emp123')