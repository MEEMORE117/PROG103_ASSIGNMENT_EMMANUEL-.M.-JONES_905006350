
# PROG103 - Principles of Structured Programming
# Assignment 1: Attendance Tracking System
# SDG 4 - Quality Education: Helps monitor student attendance
#          to ensure no student falls behind academically.

PASSING_ATTENDANCE = 75
MAX_STUDENTS = 10

attendance_records = []

def add_student():
    """Accepts student name and attendance data, then stores it."""

    if len(attendance_records) >= MAX_STUDENTS:
        print("Maximum student limit reached.")
        return

    name = input("Enter student name: ").strip()
    classes_attended = int(input("Classes attended: "))
    total_classes = int(input("Total classes held: "))


    if total_classes <= 0:
        print("Total classes must be greater than zero.")
        return

    percentage = round((classes_attended / total_classes) * 100, 2)


    record = {
        "name": name,
        "attended": classes_attended,
        "total": total_classes,
        "percentage": percentage
    }

    attendance_records.append(record)
    print(f"\n Record added! {name} has {percentage}% attendance.")

    if percentage < PASSING_ATTENDANCE:
        print(f" WARNING: {name} is AT RISK (below {PASSING_ATTENDANCE}%)!")
    else:
        print(f" {name} meets the attendance requirement.")

def display_summary():
    """Loops through records and displays a formatted attendance report."""

    if len(attendance_records) == 0:
        print("No records found. Please add students first.")
        return

    print("\n" + "=" * 50)
    print("       ATTENDANCE SUMMARY REPORT")
    print("=" * 50)

    total_pct = 0.0
    at_risk_count = 0
    highest = -1
    lowest = 101
    top_student = ""
    low_student = ""

    for record in attendance_records:
        pct = record["percentage"]
        status = "PASS" if pct >= PASSING_ATTENDANCE else "AT RISK"

        print(f"  {record['name']:<20} {pct}%  [{status}]")

        total_pct += pct
        at_risk_count += 1 if pct < PASSING_ATTENDANCE else 0

        # Track highest and lowest
        if pct > highest:
            highest = pct
            top_student = record["name"]
        if pct < lowest:
            lowest = pct
            low_student = record["name"]

    class_average = round(total_pct / len(attendance_records), 2)

    print("=" * 50)
    print(f"  Total Students   : {len(attendance_records)}")
    print(f"  Class Average    : {class_average}%")
    print(f"  Highest Attendance: {highest}% ({top_student})")
    print(f"  Lowest Attendance : {lowest}% ({low_student})")
    print(f"  Students At Risk  : {at_risk_count}")
    print("=" * 50)

def main():
    """Main function: displays menu and handles user choices."""

    print("=" * 50)
    print("   ATTENDANCE TRACKING SYSTEM")
    print("   SDG 4: Quality Education")
    print("=" * 50)

    while True:
        print("\n1. Add Student")
        print("2. View Summary")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_summary()
        elif choice == "3":
            print("\nThank you for using the Attendance Tracking System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

main()
