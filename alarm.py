class Alarm:
    def __init__(self, alarm_time, label):
        self.alarm_time = alarm_time
        self.label = label
        self.active = True

    def trigger(self):
        self.active = False

    def __str__(self):
        status = "Active" if self.active else "Triggered"
        return f"{self.alarm_time} | {self.label} | {status}"