import time
from datetime import datetime
import winsound  # For sound alerts (Windows only)

# Step 1: Get medicine info
num = int(input("How many medicines do you want to set reminders for? "))
medicines = []
for i in range(1, num+1):
    name = input(f"Enter name of medicine {i}: ")
    reminder_time = input(f"Enter time for {name} (HH:MM in 24-hour format): ")
    medicines.append({"name": name, "time": reminder_time, "taken": False})

print("\nMedicine reminders are set! The program will keep running...\n")

# Step 2: Loop to check time
while True:
    current_time = datetime.now().strftime("%H:%M")
    for med in medicines:
        if current_time == med["time"] and not med["taken"]:
            print(f"💊 Reminder: Time to take your medicine - {med['name']}")
            winsound.Beep(1000, 500)
            response = input(f"Type 'taken' once you have taken {med['name']}: ").lower()
            if response == "taken":
                med["taken"] = True
                print(f"✅ {med['name']} marked as taken.\n")

    # Auto-exit if all medicines are taken
    if all(med["taken"] for med in medicines):
        print("🎉 All medicines taken! Program will now exit.")
        break

    time.sleep(60)  # Wait 60 seconds before checking again
