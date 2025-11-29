import mysql.connector
import psycopg2
import json

# ---------- MySQL connection ----------
mysql_conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bingo"
)
mysql_cursor = mysql_conn.cursor(dictionary=True)

mysql_cursor.execute("SELECT r1, r2, r3 FROM tickets_lake")
tickets = mysql_cursor.fetchall()

# ---------- PostgreSQL connection ----------
pg_conn = psycopg2.connect(
    host="localhost",
    database="mydb",
    user="myuser",
    password="mypassword",
    port="5432"
)
pg_cursor = pg_conn.cursor()

# ---------- Function to reconstruct ticket ----------
def reconstruct_ticket(r1, r2, r3):
    rows = [
        [int(r1[i:i+2]) for i in range(0, len(r1), 2)],
        [int(r2[i:i+2]) for i in range(0, len(r2), 2)],
        [int(r3[i:i+2]) for i in range(0, len(r3), 2)]
    ]

    ticket = [[0]*9 for _ in range(3)]

    for ridx, row in enumerate(rows):
        for num in row:
            if num == 0:
                continue
            col = num // 10
            if num == 90:
                col = 8
            ticket[ridx][col] = num

    return ticket

# ---------- Prepare data for bulk insert ----------
data_to_insert = [
    (json.dumps(reconstruct_ticket(t['r1'], t['r2'], t['r3'])), False)
    for t in tickets
]

# ---------- Bulk insert into PostgreSQL ----------
pg_cursor.executemany(
    'INSERT INTO core_tickets (ticket_data, "used") VALUES (%s, %s)',
    data_to_insert
)
pg_conn.commit()

print(f"Uploaded {len(tickets)} tickets to PostgreSQL!")

# ---------- Close connections ----------
mysql_cursor.close()
mysql_conn.close()
pg_cursor.close()
pg_conn.close()
