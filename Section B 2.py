name = input ("Enter a employee name : ")

present = 0
absent = 0

for day in range(1, 8) :
    status = input("Enter attendence for day" + str(day) + " (P/A) :").upper()

    if status == "P" :
        prsent += 1
    elif status == "A" :
        absent += 1

    else :
        print("Invalid input. Please enter 'P' for present or 'A' for absent.")

        continue

    total_days = present + absent

    percentage_present = (present / 7) * 100

    print("\n--- Attendance Report ---")
    print("Employee Name:", name)
    print("Total Days Present:", present)
    print("Total Days Absent:", absent)
    print("Attendance Percentage :", percentage_present, "%")

    if percentage_present >= 90 :
        print("Bonus Status : Eligible for attendance bonus.")
    else :
        print("Bonus Status : Not eligible for attendance bonus.")