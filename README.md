# Alarm Clock CLI

## Problem Statement

Build a command-line alarm clock application in Python.

## Requirement Refinement

Since detailed requirements were not provided, the following assumptions were made:

### Functional Requirements

- Add alarm
- View alarms
- Delete alarms
- Trigger alarm when time matches

### Non Functional Requirements

- Python CLI application
- No database
- Maintainable code

## Assumptions

- Alarm time is entered in HH:MM format.
- Alarm exists only while application is running.

## Design Decisions

The application uses:

- Alarm class
- AlarmManager class

This separates alarm data from alarm operations.

## AI Usage

AI was used to:

- Refine requirements
- Design application structure
- Review implementation approach

All generated outputs were manually reviewed and validated before implementation.

## Future Improvements

- Snooze
- Recurring alarms
- Alarm sounds
- Persistent storage