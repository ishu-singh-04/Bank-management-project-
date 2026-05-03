import mysql.connector

def get_schema():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='thor9027',
            database='bank_management'
        )
        cursor = conn.cursor()
        
        cursor.execute("SHOW TABLES")
        tables = [t[0] for t in cursor.fetchall()]
        
        for table in tables:
            print(f"\n--- Table: {table} ---")
            cursor.execute(f"SHOW CREATE TABLE {table}")
            print(cursor.fetchone()[1])
            
        cursor.execute("SHOW TRIGGERS")
        triggers = cursor.fetchall()
        if triggers:
            print("\n--- Triggers ---")
            for trigger in triggers:
                print(trigger)
        else:
            print("\nNo triggers found.")
            
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    get_schema()
