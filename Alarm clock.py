
from datetime import datetime, timedelta
import time

# Load alarms from file
try:
    with open("alarms.txt", "r") as file:
        alarms = [line.strip() for line in file]
except FileNotFoundError:
    alarms = []

# Add new alarms
while True:
    alarm = input("Enter alarm time (HH:MM:SS) or 'done': ")

    if alarm.lower() == "done":
        break

    alarms.append(alarm)

# Save alarms to file
with open("alarms.txt", "w") as file:
    for alarm in alarms:
        file.write(alarm + "\n")

print("Alarms Saved Successfully!")

# Alarm checking
while True:
    current_time = datetime.now().strftime("%H:%M:%S")

    for alarm in alarms[:]:

        if current_time == alarm:

            print("\n ALARM RINGING!")
            print("\a")  # System beep

            choice = input(
                "Enter 1 to Stop or 2 to Snooze (5 min): "
            )

            if choice == "1":
                alarms.remove(alarm)

            elif choice == "2":
                snooze_time = (
                    datetime.now() + timedelta(minutes=5)
                ).strftime("%H:%M:%S")

                alarms.append(snooze_time)
                alarms.remove(alarm)

                print("Alarm snoozed until", snooze_time)

    if len(alarms) == 0:
        print("No alarms remaining.")
        break

    time.sleep(1)
