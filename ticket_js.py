import random

class TambolaTicket:
    def __init__(self):
        # 3 rows, 9 columns, all initialized to 0
        self._entries = [[0 for _ in range(9)] for _ in range(3)]

    @property
    def num_of_entries(self):
        return sum(1 for row in self._entries for c in row if c)

    @property
    def is_completed(self):
        return self.num_of_entries == 15

    def is_row_completed(self, row_index):
        return sum(1 for c in self._entries[row_index] if c) == 5

    def is_col_completed(self, col_index):
        return sum(1 for row in self._entries if row[col_index]) == 3

    def update_entry(self, row_index, col_index, value):
        self._entries[row_index][col_index] = value

    def get_column_values(self, col_index):
        return [row[col_index] for row in self._entries]

    def get_row_values(self, row_index):
        return self._entries[row_index]

    def generate(self):
        # Group numbers: 1-10, 11-20, ..., 81-90
        numbers = [
            list(range(1, 10)),   # 1–9
            list(range(10, 20)),  # 10–19
            list(range(20, 30)),  # 20–29
            list(range(30, 40)),  # 30–39
            list(range(40, 50)),  # 40–49
            list(range(50, 60)),  # 50–59
            list(range(60, 70)),  # 60–69
            list(range(70, 80)),  # 70–79
            list(range(80, 91)),  # 80–90
        ]

        # First pass: one number per column
        for c_index in range(9):
            if not numbers[c_index]:
                continue
            random_index = random.randint(0, len(numbers[c_index]) - 1)
            selected_number = numbers[c_index][random_index]
            possible_rows = [r for r in range(3) if not self.is_row_completed(r)]
            random_row = random.choice(possible_rows)
            if not self.is_col_completed(c_index) and self._entries[random_row][c_index] == 0:
                self.update_entry(random_row, c_index, selected_number)
                numbers[c_index].pop(random_index)

        # Recursive fill
        def fill_recursively():
            for r_index in range(3):
                for c_index in range(9):
                    if not numbers[c_index]:
                        continue
                    random_index = random.randint(0, len(numbers[c_index]) - 1)
                    selected_number = numbers[c_index][random_index]
                    set_or_not = random.random() > 0.5
                    if (set_or_not and not self.is_completed and
                        not self.is_row_completed(r_index) and
                        not self.is_col_completed(c_index) and
                        self._entries[r_index][c_index] == 0):
                        self.update_entry(r_index, c_index, selected_number)
                        numbers[c_index].pop(random_index)
            if not self.is_completed:
                fill_recursively()
            else:
                self.sort()

        fill_recursively()

    def sort(self):
        ticket = self._entries
        for col in range(9):
            col_vals = [(ticket[row][col], row) for row in range(3) if ticket[row][col] != 0]
            col_vals.sort()
            # Place sorted values back in their rows
            idx = 0
            for val, row in sorted((row, row) for _, row in col_vals):
                if ticket[row][col] != 0:
                    ticket[row][col] = col_vals[idx][0]
                    idx += 1

    def to_string(self):
        lines = []
        lines.append("-------------------------------------------")
        for row in self._entries:
            line = " | ".join(f"{c:2}" if c != 0 else "  " for c in row)
            lines.append(line)
            lines.append("-------------------------------------------")
        return "\n".join(lines)

def generate_tickets_to_file(filename, num_tickets):
    with open(filename, "w") as f:
        for i in range(num_tickets):
            ticket = TambolaTicket()
            ticket.generate()
            f.write(f"Ticket #{i+1}\n")
            f.write(ticket.to_string())
            f.write("\n\n")

if __name__ == "__main__":
    print("This program generates Tambola Tickets and writes them to a file.")
    num_tickets = int(input("How many tickets (0 to quit)? "))
    if num_tickets > 0:
        filename = input("Enter file name: ")
        generate_tickets_to_file(filename, num_tickets)
        print(f"{num_tickets} tickets written to {filename}")