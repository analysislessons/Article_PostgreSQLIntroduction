import psycopg

# Connection details
DB_PARAMS = {
    "host": "localhost",
    "port": 5432,
    "dbname": "my_new_db",
    "user": "my_user",
    "password": "my_password"
}

try:
    with psycopg.connect(**DB_PARAMS) as conn:
        print("Connected! Type your SQL query (or 'q' or 'exit' to quit).")
        while True:
            query = input("psql > ")
            if query.lower() in ['q', 'exit']:
                print("Exiting interactive mode.")
                break
            
            if not query.strip():
                continue

            try:
                with conn.cursor() as cur:
                    cur.execute(query)
                    
                    # If the query returns data (like SELECT)
                    if cur.description:
                        colnames = [desc[0] for desc in cur.description]
                        print(" | ".join(colnames))
                        print("-" * (len(" | ".join(colnames))))
                        for row in cur.fetchall():
                            print(" | ".join(map(str, row)))
                    else:
                        print(f"Success: {cur.statusmessage}")
                
                conn.commit()
                
            except Exception as e:
                print(f"Query error: {e}")
                conn.rollback()

except Exception as e:
    print(f"Connection error: {e}")