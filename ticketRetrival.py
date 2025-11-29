import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",       # your MySQL username
    password="",       # your MySQL password
    database="bingo" # replace with your database name
)

cursor = conn.cursor(dictionary=True)

# Example: fetch all tickets
cursor.execute("SELECT tid, r1, r2, r3, tid FROM tickets_lake limit 2")

tickets = cursor.fetchall()
def reconstruct_ticket(r1, r2, r3):
    rows = [[int(r1[i:i+2]) for i in range(0, len(r1), 2)],
            [int(r2[i:i+2]) for i in range(0, len(r2), 2)],
            [int(r3[i:i+2]) for i in range(0, len(r3), 2)]]

    ticket = [[0]*9 for _ in range(3)]

    for ridx, row in enumerate(rows):
        for num in row:
            if num == 0:
                continue
            col = num // 10
            if num == 90: 
                col = 8  # special case for 90
            ticket[ridx][col] = num

    return ticket

# Print tickets
for t in tickets:
    # print(f"Ticket {t['tid']} -> r1={t['r1']}, r2={t['r2']}, r3={t['r3']}, tid={t['tid']}")
    
    print(reconstruct_ticket(t['r1'],t['r2'],t['r3']))
cursor.close()
conn.close()
