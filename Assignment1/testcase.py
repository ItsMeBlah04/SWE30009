from tabulate import tabulate
import operator

class TestCase:
    def __init__(self):
        self.ops = ["+", "-", "*"]
        self.funcs = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
        }
        self.actual_triple = ("+", "*", "-")

    def apply_op(self, x, y, op: str) -> int:
        return self.funcs[op](x, y)

    def compute_expr(self, a: int, b: int, op1: str, op2: str, op3: str) -> int:
        part2 = self.apply_op(2, b, op2)  
        part1 = self.apply_op(a, part2, op1)
        c = self.apply_op(part1, 10, op3)    
        return c

    def run_permutations(self, a: int, b: int):
        """Return rows for a single B, marking the actual row and whether each row equals correct output."""
        actual_val = a + 2 * b - 10
        rows = []
        case_no = 0
        for op1 in self.ops:
            for op2 in self.ops:
                for op3 in self.ops:
                    case_no += 1
                    c = self.compute_expr(a, b, op1, op2, op3)
                    program = f"(A {op1} 2 {op2} B) {op3} 10"
                    note = ""
                    if (op1, op2, op3) == self.actual_triple:
                        note = "actual"
                    equal = "yes" if c == actual_val else "no"
                    rows.append([case_no, program, a, b, c, equal, note])
        return rows

    def print_table(self, rows):
        headers = ["Case", "Program", "A", "B", "C", "EqualToCorrect", "Note"]
        print(tabulate(rows, headers=headers, tablefmt="grid"))

    def masking_summary_for_B(self, rows):
        """From a rows table for one B, return indexes of non actual rows that equal the correct output."""
        masked_idxs = []
        for case, program, A, B, C, equal, note in rows:
            if equal == "yes" and note != "actual":
                masked_idxs.append((case, program))
        return masked_idxs

    def run_range_B(self, a: int, b_start: int, b_end: int):
        """Iterate B in inclusive range and print each table. Then print a summary of masking Bs."""
        summary = []  
        for b in range(b_start, b_end + 1):
            print(f"\n=== Results for B = {b} ===")
            rows = self.run_permutations(a, b)
            self.print_table(rows)
            masked = self.masking_summary_for_B(rows)
            indices_csv = ",".join(str(idx) for idx, _ in masked) if masked else ""
            summary.append([b, len(masked), indices_csv])

        print("\n=== Masking summary over B range ===")
        print(tabulate(summary, headers=["B", "MaskedCasesCount", "MaskedCaseIndexes"], tablefmt="grid"))

        masked_only = [row for row in summary if row[1] > 0]
        if masked_only:
            print("\nB values that fail to detect all faults (masking occurs):")
            print(tabulate(masked_only, headers=["B", "MaskedCasesCount", "MaskedCaseIndexes"], tablefmt="grid"))
        else:
            print("\nNo masking detected for any B in the given range.")

def parse_B_input(text: str):
    """
    Accept either a single integer like '5'
    or a range like '3:12' (inclusive).
    Returns ('single', b) or ('range', b_start, b_end)
    """
    text = text.strip()
    if ":" in text:
        left, right = text.split(":", 1)
        b1 = int(left.strip())
        b2 = int(right.strip())
        if b1 <= b2:
            return ("range", b1, b2)
        else:
            return ("range", b2, b1)
    else:
        return ("single", int(text))

if __name__ == "__main__":
    tc = TestCase()
    a = int(input("Enter A: "))
    b_text = input("Enter B, or a range start:end (inclusive): ")
    kind = parse_B_input(b_text)
    if kind[0] == "single":
        _, b = kind
        rows = tc.run_permutations(a, b)
        tc.print_table(rows)
        masked = tc.masking_summary_for_B(rows)
        if masked:
            idx_list = ", ".join(str(i) for i, _ in masked)
            print(f"\nMasking detected for B={b}. Non actual rows equal the correct output at cases: {idx_list}")
        else:
            print(f"\nNo masking detected for B={b}.")
    else:
        _, b_start, b_end = kind
        tc.run_range_B(a, b_start, b_end)
