import csv
from operations import load_data


def export_reports():

    students = load_data()

    with open("students_report.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Name",
            "Course",
            "Email"
        ])

        for s in students:

            writer.writerow([
                s["id"],
                s["name"],
                s["course"],
                s["email"]
            ])

    print("Report Exported Successfully")