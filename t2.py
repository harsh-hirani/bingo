import random
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Spacer
from reportlab.lib.units import mm

# --- TICKET GENERATION ---
def generate_ticket():
    # Generate one valid Housie ticket
    ticket = [[0] * 9 for _ in range(3)]
    columns = [list(range(1 + i * 10, 11 + i * 10)) for i in range(9)]
    columns[0] = list(range(1, 10))
    columns[8] = list(range(80, 91))

    for col in columns:
        random.shuffle(col)

    col_counts = [3] * 9  # 27 values total, we’ll trim to 15
    while sum(col_counts) > 15:
        i = random.choice([j for j in range(9) if col_counts[j] > 0])
        col_counts[i] -= 1

    for col_idx, count in enumerate(col_counts):
        chosen_rows = random.sample(range(3), count)
        for row in chosen_rows:
            ticket[row][col_idx] = columns[col_idx].pop()

    return ticket

def generate_tickets(n):
    return [generate_ticket() for _ in range(n)]

# --- PDF GENERATION ---
def create_pdf(tickets, filename):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    elements = []
    ticket_width = 180  # mm
    ticket_height = 50  # mm

    for idx, ticket in enumerate(tickets):
        data = [[f"{num:02}" if num else "" for num in row] for row in ticket]
        table = Table(
            data,
            colWidths=[ticket_width / 9 * mm] * 9,
            rowHeights=[ticket_height / 3 * mm] * 3
        )

        table.setStyle(TableStyle([
            ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))

        elements.append(table)
        elements.append(Spacer(1, 10 * mm))  # spacing between tickets

    doc.build(elements)

# --- MAIN ---
if __name__ == "__main__":
    try:
        count = int(input("How many tickets to generate? (0 to quit): "))
        if count <= 0:
            print("No tickets generated.")
        else:
            filename = input("Enter file name to save tickets (without extension): ").strip()
            if not filename:
                filename = "tickets"
            if not filename.lower().endswith(".pdf"):
                filename += ".pdf"
            tickets = generate_tickets(count)
            create_pdf(tickets, filename)
            print(f"✅ {count} tickets saved to {filename}")
    except ValueError:
        print("❌ Please enter a valid number.")
    except Exception as e:
        print(f"❌ Error: {e}")
