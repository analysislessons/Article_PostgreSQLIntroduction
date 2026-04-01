import psycopg
import csv

# Connection details
DB_PARAMS = {
    "host": "localhost",
    "port": 5432,
    "dbname": "my_new_db",
    "user": "my_user",
    "password": "my_password"
}

try:
    # Connect to PostgreSQL
    with psycopg.connect(**DB_PARAMS) as conn:
        with conn.cursor() as cur:
            # Load rows from the 2nd CSV file (students_30.csv)
            # We use the COPY command for high performance
            with open('students_30.csv', 'r') as f:
                with cur.copy("COPY students (name, email, enrollment_date) FROM STDIN WITH (FORMAT CSV, HEADER)") as copy:
                    while data := f.read(1048576): # 1 MB chunks
                        copy.write(data)
            
            print("Data from students_30.csv loaded successfully.")
            
            # Count the total number of students in the table
            cur.execute("SELECT COUNT(*) FROM students;")
            total_count = cur.fetchone()[0]
            print(f"Total students in database: {total_count}")
            
except Exception as e:
    print(f"An error occurred: {e}")