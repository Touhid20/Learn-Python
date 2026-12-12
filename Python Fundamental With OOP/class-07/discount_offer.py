from datetime import datetime
# day input and vaidation checck
while True:
    day_input = input("Enter day: ").strip().lower()
    if day_input in ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"):
        break
    else:
        print("Invalid day! Please enter a valid day")

# time input and validation check
while True:
    time_input = input("Enter the time in 24-hour format (HH:MM, e.g., 14:30): ").strip()
    try:
        parsed_time = datetime.strptime(time_input, "%H:%M")
        if parsed_time.strftime("%H:%M") ==  time_input:
            visit_time = parsed_time.time()
            break
        else:
             print("Invalid format! Use two digits for hour and minute (HH:MM), e.g., 09:05.")
    except ValueError:
         print("Invalid time! Please enter a valid time between 00:00 and 23:59.")

# Set Discount time
five_pm = datetime.strptime("17:00", "%H:%M").time()
three_pm = datetime.strptime("15:00", "%H:%M").time()

# if - elif - else diye discount ber kora
if day_input in ("monday", "tuesday", "wednesday", "thursday", "friday"):
    if visit_time < five_pm:
        print("No discount on weekdays before 5:00 PM.")
    else:
        print("You get a 10% discount on the total bill amount!")
elif day_input in ("saturday", "sunday"):
    if visit_time < three_pm:
        print("You get a 5% discount on the total bill amount!")
    else:
        print("You get a 7% discount on the total bill amount!")
else:
    print("Invalid input.")
