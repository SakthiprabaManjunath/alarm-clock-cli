# Alarm Clock CLI

## Problem Statement

Build a command-line alarm clock application in Python.

## Requirement Refinement

Since no detailed specification was provided, assumptions were made to define a practical scope for the solution.

### Functional Requirements

* Add alarm
* List alarms
* Delete alarms
* Trigger alarm when current time matches configured time

### Non Functional Requirements

* Python CLI application
* No database
* Maintainable and modular design
* Uses only standard library

## Assumptions

* Time format is HH:MM (24-hour format)
* Alarms are stored in memory only
* Application runs continuously while monitoring alarms

## Design Decisions

### Alarm Class

Represents a single alarm.

Attributes:

* alarm_time
* label
* active

### AlarmManager Class

Responsible for:

* Creating alarms
* Listing alarms
* Deleting alarms
* Monitoring alarms

This separation improves maintainability and follows object-oriented design principles.

## AI Usage

AI tools were used to:

* Refine requirements
* Explore design alternatives
* Review implementation ideas
* Improve documentation

## Implementation Plan

### Phase 1

Understand requirements and define scope.

### Phase 2

Design application structure.

- Alarm class
- AlarmManager class

### Phase 3

Implement core features.

- Add alarm
- List alarms
- Delete alarms
- Trigger alarms

### Phase 4

Validate inputs and test functionality.

### Phase 5

Document design decisions and future enhancements.

## Project Structure

AlarmClockCLI/

├── main.py

├── alarm.py

├── alarm_manager.py

├── README.md

└── requirements.txt

## Running the Application

python main.py

## Features

* Add Alarm
* List Alarms
* Delete Alarm
* Input Validation
* Alarm Trigger Monitoring
* Active/Triggered Status Tracking

## Future Improvements

* Recurring alarms
* Snooze functionality
* Persistent storage
* Sound notifications
* Time zone support
