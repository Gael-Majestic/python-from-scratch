# Lecture 18 - reading a CSV file, computing results, writing a CSV report.
# Run:  python lectures/18-files/examples/csv_report.py

import csv
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    marks_file = Path(tmp) / "marks.csv"
    # A spreadsheet export. Note the name with a comma: the csv module quotes it correctly.
    marks_file.write_text(
        'name,course,test1,test2\nAmara,Python,72,85\n"Nkosi, Thandi",Python,91,88\nBen,Data,55,38\n',
        encoding="utf-8",
    )
    print("The raw file:")
    print(marks_file.read_text(encoding="utf-8"))

    print("Splitting on commas by hand goes wrong for the quoted name:")
    third_line = marks_file.read_text(encoding="utf-8").splitlines()[2]
    print(f"  {third_line.split(',')}\n")

    results = []
    with open(marks_file, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):  # each row: a dict keyed by the header line
            average = (int(row["test1"]) + int(row["test2"])) / 2  # values are strings: convert
            results.append(
                {"name": row["name"], "average": average, "result": "pass" if average >= 50 else "fail"}
            )
            print(f"  read {row}")

    report_file = Path(tmp) / "report.csv"
    with open(report_file, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "average", "result"])
        writer.writeheader()
        writer.writerows(results)

    print("\nThe report file we wrote:")
    print(report_file.read_text(encoding="utf-8"))

    assert results[1]["name"] == "Nkosi, Thandi" and results[1]["average"] == 89.5
    assert results[2]["result"] == "fail"
