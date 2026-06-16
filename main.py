import threading
import time

from datetime import datetime

from alarm_manager import AlarmManager


manager = AlarmManager()


def monitor_alarm():

    while True:

        manager.check_alarms()

        time.sleep(10)


background_thread = threading.Thread(
    target=monitor_alarm,
    daemon=True
)

background_thread.start()


def validate_time(alarm_time):

    try:

        datetime.strptime(
            alarm_time,
            "%H:%M"
        )

        return True

    except ValueError:

        return False


while True:

    print(
        f"\nCurrent Time: "
        f"{datetime.now().strftime('%H:%M:%S')}"
    )

    print("\n")
    print("=" * 40)
    print("PYTHON CLI ALARM CLOCK")
    print("=" * 40)

    print("1. Add Alarm")
    print("2. List Alarms")
    print("3. Delete Alarm")
    print("4. Exit")

    choice = input(
        "\nEnter your choice: "
    ).strip()

    if choice == "1":

        alarm_time = input(
            "Enter time (HH:MM): "
        ).strip()

        if not validate_time(
            alarm_time
        ):

            print(
                "Invalid time format."
            )

            continue

        label = input(
            "Enter label: "
        ).strip()

        manager.add_alarm(
            alarm_time,
            label
        )

        print(
            "Alarm added successfully."
        )

    elif choice == "2":

        manager.list_alarms()

    elif choice == "3":

        manager.list_alarms()

        try:

            index = int(
                input(
                    "Enter alarm number to delete: "
                )
            ) - 1

            manager.delete_alarm(index)

        except ValueError:

            print(
                "Please enter a valid number."
            )

    elif choice == "4":

        print(
            "\nExiting Alarm Clock."
        )

        break

    else:

        print(
            "Invalid menu option."
        )