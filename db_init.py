import psycopg

conn= psycopg.connect(
    dbname='clinicalrecall',
    user='nikhil',
    host='localhost',
    password='nikhil',
    port='5432'
)

cur = conn.cursor()


print("connected to db")