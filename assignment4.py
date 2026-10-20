import csv


def read_attendence():
    records = []

    try:
        with open("attendance.csv", "r", newline="") as file:
            r = csv.reader(file)

            for row in r:
                if len(row) == 0:
                    continue

                if row[0].strip().lower() == "employee_name":
                    continue

                if len(row) != 3:
                    print("Invalid record skipped:", row)
                    continue

                name = row[0].strip()
                date = row[1].strip()
                status = row[2].strip().capitalize()

                if name == "" or date == "":
                    print("Invalid record skipped:", row)
                    continue

                if status == "Present" or status == "Absent":
                    records.append([name, date, status])
                else:
                    print("Invalid status skipped:", row)

    except FileNotFoundError:
        print("attendance.csv file not found!")

    return records


def calculate_attendence(records):
    attendence = {}

    for row in records:
        name = row[0]
        status = row[2]

        if name not in attendence:
            attendence[name] = [0, 0]

        if status == "Present":
            attendence[name][0] += 1
        else:
            attendence[name][1] += 1

    return attendence


def generate_report(attendence):
    try:
        with open("attendance_report.txt", "w") as file:
            file.write("EMPLOYEE ATTENDANCE REPORT\n")
            file.write("===========================\n\n")

            if len(attendence) == 0:
                file.write("No valid attendance records found.\n")

            for name in attendence:
                present = attendence[name][0]
                absent = attendence[name][1]
                total = present + absent

                percentage = (present / total) * 100

                file.write("Employee: " + name + "\n")
                file.write("Present days: " + str(present) + "\n")
                file.write("Absent days: " + str(absent) + "\n")
                file.write(
                    "Attendance percentage: "
                    + str(round(percentage, 2)) + "%\n"
                )

                if percentage < 75:
                    file.write("Warning: Attendance below 75%\n")

                file.write("\n")

        print("Attendance report created successfully.")

    except OSError:
        print("Error while creating attendance report!")


def add_attendence():
    try:
        with open("attendance.csv", "a", newline="") as file:
            w = csv.writer(file)

            while True:
                print("\nEnter attendance details")

                name = input("Enter employee name: ").strip()
                date = input("Enter date (YYYY-MM-DD): ").strip()
                status = input(
                    "Enter status (Present/Absent): "
                ).strip().capitalize()

                if name == "" or date == "":
                    print("Name and date cannot be empty!")
                    continue

                if status != "Present" and status != "Absent":
                    print("Enter Present or Absent.")
                    continue

                w.writerow([name, date, status])
                print("Attendance record added successfully.")

                choice = input(
                    "Add another attendance record? (yes/no): "
                ).strip().lower()

                if choice != "yes":
                    break

        records = read_attendence()
        attendence = calculate_attendence(records)
        generate_report(attendence)

    except OSError:
        print("Error while adding attendance record!")


def main():
    while True:
        print("\nEMPLOYEE ATTENDANCE MANAGEMENT SYSTEM")
        print("1. View attendance report")
        print("2. Add attendance records")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            records = read_attendence()
            attendence = calculate_attendence(records)
            generate_report(attendence)

        elif choice == "2":
            add_attendence()

        elif choice == "3":
            print("Program closed.")
            break

        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


main()