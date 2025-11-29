import random

COLUMN_RANGES = [
    range(1, 10), range(10, 20), range(20, 30),
    range(30, 40), range(40, 50), range(50, 60),
    range(60, 70), range(70, 80), range(80, 91)
]

def generate_col_distribution():
    while True:
        col_counts = [1] * 9
        remaining = 6
        while remaining > 0:
            i = random.randint(0, 8)
            if col_counts[i] < 3:
                col_counts[i] += 1
                remaining -= 1
        if col_counts.count(2) <= 5:
            return col_counts

def fill_ticket_numbers(col_counts):
    ticket_numbers = []
    for i, count in enumerate(col_counts):
        available = list(COLUMN_RANGES[i])
        if len(available) < count:
            return None
        nums = random.sample(available, count)
        ticket_numbers.append(sorted(nums))
    return ticket_numbers

def place_in_matrix(col_counts, ticket_numbers):
    matrix = [[0] * 9 for _ in range(3)]
    row_counts = [0, 0, 0]

    for col in range(9):
        nums = ticket_numbers[col]
        num_needed = len(nums)
        possible_rows = [i for i in range(3) if row_counts[i] < 5]

        if len(possible_rows) < num_needed:
            return None  # Retry

        rows = random.sample(possible_rows, num_needed)
        for r, num in zip(rows, nums):
            matrix[r][col] = num
            row_counts[r] += 1
    return matrix

def format_ticket(matrix):
    return "\n".join(
        " ".join(f"{num:2}" if num else "  " for num in row).rstrip()
        for row in matrix
    )

def generate_ticket():
    while True:
        col_counts = generate_col_distribution()
        ticket_numbers = fill_ticket_numbers(col_counts)
        if not ticket_numbers:
            continue
        matrix = place_in_matrix(col_counts, ticket_numbers)
        if matrix:
            return matrix

def main():
    try:
        count = int(input("How many tickets to generate? (0 to quit): "))
        if count <= 0:
            return
        filename = input("Enter file name to save tickets: ").strip()
        if not filename.endswith(".txt"):
            filename += ".txt"

        with open(filename, "w") as f:
            for i in range(1, count + 1):
                ticket = generate_ticket()
                f.write(f"Ticket {i}:\n")
                f.write(format_ticket(ticket))
                f.write("\n\n")

        print(f"✅ {count} ticket(s) saved to '{filename}'")
    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    main()
