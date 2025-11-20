# Taskboard CLI v 1.0

Simple command-line task manager built in Python.  
Stores tasks in a JSON file and supports add, remove, list, filter, save, load, and clear operations.

## Project Structure
```bash
taskboard/
│
├── taskboard.py # Main program
├── tasks.json # Persistent task storage
└── README.md # Documentation
```

## Features
- Add tasks with title, due date, priority, category
- Remove tasks by title
- View all, pending, completed, category-filtered, priority-filtered, and overdue tasks
- Save tasks to JSON
- Load tasks from JSON
- Clear all tasks
- Automatically saves on exit

## Requirements
- Python 3.11+
- No external libraries required

## Run
```bash
python taskboard.py
```