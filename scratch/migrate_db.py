import mysql.connector

try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='thor9027',
        database='bank_management'
    )
    cursor = conn.cursor()
    
    # Add Password to branch table if not exists
    try:
        cursor.execute("ALTER TABLE branch ADD COLUMN Password VARCHAR(255) AFTER IFSC")
        print("Added Password column to branch table.")
    except mysql.connector.Error as err:
        if err.errno == 1060: # Duplicate column name
            print("Password column already exists in branch table.")
        else:
            raise err

    # Add Is_Verified to employee table if not exists
    try:
        cursor.execute("ALTER TABLE employee ADD COLUMN Is_Verified TINYINT(1) DEFAULT 0")
        print("Added Is_Verified column to employee table.")
    except mysql.connector.Error as err:
        if err.errno == 1060: # Duplicate column name
            print("Is_Verified column already exists in employee table.")
        else:
            raise err

    # Set existing employees to verified
    cursor.execute("UPDATE employee SET Is_Verified = 1")
    print("Marked existing employees as verified.")

    # Set default password for existing branches for testing
    cursor.execute("UPDATE branch SET Password = 'admin'") # Default password for existing branches
    print("Set default password for existing branches.")

    conn.commit()
    conn.close()
    print("Database migration successful.")

except Exception as e:
    print('ERROR:', e)
