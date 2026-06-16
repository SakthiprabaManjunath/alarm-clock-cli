import unittest
from alarm_manager import AlarmManager

class TestAlarmManager(unittest.TestCase):

    def test_add_alarm(self):
        manager = AlarmManager()
        manager.add_alarm("10:00", "Meeting")
        self.assertEqual(len(manager.alarms), 1)

    def test_delete_alarm(self):
        manager = AlarmManager()
        manager.add_alarm("10:00", "Meeting")
        manager.delete_alarm(0)
        self.assertEqual(len(manager.alarms), 0)

if __name__ == "__main__":
    unittest.main()