import csv
import sys
from typing import List


def convert_markdown_table_to_csv(input_path: str, output_path: str) -> None:
    """
    Read a markdown pipe-delimited table from `input_path`
    and write it as CSV to `output_path`.
    """
    # 1. Read only the table lines (those starting with "|")
    with open(input_path, "r", encoding="utf-8") as f:
        lines: List[str] = [ln.strip() for ln in f if ln.strip().startswith("|")]

    if len(lines) < 2:
        raise ValueError("No markdown table found in the file.")

    # 2. Parse header row
    header_line = lines[0]
    headers = [h.strip() for h in header_line.strip("|").split("|")]

    rows: List[List[str]] = []

    # 3. Parse data rows (skip header + separator line)
    for line in lines[2:]:
        # skip empty / separator-like lines
        stripped = line.replace("|", "").strip()
        if not stripped or set(stripped) <= {"-", " "}:
            continue

        cols = [c.strip() for c in line.strip("|").split("|")]

        # If column count does not match header, skip or handle as needed
        if len(cols) != len(headers):
            # You can print debug info if you want:
            # print("Skipping malformed row:", line)
            continue

        rows.append(cols)

    # 4. Write CSV
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

    print(f"Converted markdown table from '{input_path}' to CSV at '{output_path}'.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python md_to_csv.py <input_txt_path> <output_csv_path>")
        sys.exit(1)

    in_path = sys.argv[1]
    out_path = sys.argv[2]
    convert_markdown_table_to_csv(in_path, out_path)
