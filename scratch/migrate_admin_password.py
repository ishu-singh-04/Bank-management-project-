import mysql.connector

try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='thor9027',
        database='bank_management'
    )
    cursor = conn.cursor()
    
    # Add Admin_Password to branch table
    try:
        cursor.execute("ALTER TABLE branch ADD COLUMN Admin_Password VARCHAR(255) AFTER IFSC")
        print("Added Admin_Password column to branch table.")
    except mysql.connector.Error as err:
        if err.errno == 1060: # Duplicate column name
            print("Admin_Password column already exists in branch table.")
        else:
            raise err

    # Transfer data if Password column exists and then drop it (optional, but cleaner)
    try:
        cursor.execute("UPDATE branch SET Admin_Password = Password WHERE Password IS NOT NULL")
        print("Transferred data from Password to Admin_Password.")
        # cursor.execute("ALTER TABLE branch DROP COLUMN Password")
        # print("Dropped old Password column.")
    except mysql.connector.Error:
        # Password column might not exist or some other error
        cursor.execute("UPDATE branch SET Admin_Password = 'admin'")
        print("Set default Admin_Password to 'admin'.")

    conn.commit()
    conn.close()
    print("Database migration successful.")

except Exception as e:
    print('ERROR:', e)
