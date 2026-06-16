from datetime import datetime
from alarm import Alarm


class AlarmManager:

    def __init__(self):
        self.alarms = []

    def add_alarm(self, alarm_time, label):
        self.alarms.append(Alarm(alarm_time, label))

    def list_alarms(self):

        if not self.alarms:
            print("\nNo alarms configured.\n")
            return

        print("\nConfigured Alarms")
        print("-" * 50)

        for index, alarm in enumerate(self.alarms, start=1):
            print(f"{index}. {alarm}")

        print()

    def delete_alarm(self, index):

        if index < 0 or index >= len(self.alarms):
            print("Invalid alarm selection.")
            return

        # removed_alarm = self.alarms.pop(index)

        # print(
        #     f"Deleted alarm: "
        #     f"{removed_alarm.label}"
        # )
        self.alarms.pop(index)

        print("Alarm deleted.")

    def check_alarms(self):

        current_time = datetime.now().strftime("%H:%M")

        for alarm in self.alarms:

            if (
                alarm.active
                and alarm.alarm_time == current_time
            ):

                print("\n")
                print("=" * 50)
                print("ALARM TRIGGERED")
                print(f"Label : {alarm.label}")
                print(f"Time  : {alarm.alarm_time}")
                print("=" * 50)
                print("\n")

                alarm.trigger()