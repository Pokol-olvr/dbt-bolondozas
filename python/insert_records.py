import psycopg2
from api_request import fetch_data
from datetime import datetime 

def db_conn():

    db_name = "postgres"
    db_user = "postgres"
    db_pass = "postgres"

    print("Attempting connection...")
    conn = psycopg2.connect(f"dbname={db_name} user={db_user} password={db_pass}") 
    print("Successfull conncetion.")
    return conn

def create_tale(conn):
    print("Creating table...")
    cur = conn.cursor()
    try:
        cur.execute("""
                        CREATE SCHEMA IF NOT EXISTS dev;
                        CREATE TABLE IF NOT EXISTS dev.data(
                            id SERIAL PRIMARY KEY,
                            fact_id varchar(200),
                            type varchar(50),
                            body varchar(1000),
                            inserted_at TIMESTAMP DEFAULT NOW()
                        )
                """)
        conn.commit()
    except psycopg2.ProgrammingError as e:
        print(f"Something went wrong with the querry.\n{e}")
    print("Table was created successfully.")

def insert_records(conn, data):
    try:
        cur = conn.cursor()
        cur.execute("""
                        INSERT INTO dev.data(
                            fact_id,
                            type,
                            body,
                            inserted_at
                        ) VALUES (%s,%s,%s,NOW())
                    """,(
                        data['data'][0]['id'],
                        data['data'][0]['type'], 
                        data['data'][0]['attributes']['body']
                    ))
        conn.commit()
    except psycopg2.ProgrammingError as e:
        print(f"Something went wrong with the querry.\n{e}")
    print("Data succesfully inserted.")

def main():
    try:
        data = fetch_data()
        conn = db_conn()
        create_tale(conn)
        insert_records(conn,data)
    except psycopg2.Error as e:
        print(f"Something went wrong.\n{e}")
    finally:
        if 'conn' in locals():
            conn.close
            print("Database connection closed.")


main()