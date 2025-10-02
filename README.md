# Great Thing 🎯

A beautiful and efficient command-line task management tool built with Python.

## Features

- ✨ Simple and intuitive CLI interface
- 📊 Task prioritization (low, medium, high)
- 🏷️ Tag-based organization
- 📈 Statistics and progress tracking
- 💾 JSON-based storage (no database required)
- 🎨 Color-coded output for better visibility

## Installation

```bash
chmod +x great_thing.py
```

## Usage

### Add a new task
```bash
python3 great_thing.py add "Implement new feature" --priority high --tags feature backend
```

### List all tasks
```bash
python3 great_thing.py list
```

### List tasks by status
```bash
python3 great_thing.py list --status pending
```

### List tasks by priority
```bash
python3 great_thing.py list --priority high
```

### Complete a task
```bash
python3 great_thing.py complete 1
```

### Delete a task
```bash
python3 great_thing.py delete 1
```

### View statistics
```bash
python3 great_thing.py stats
```

## Examples

```bash
# Add some tasks
python3 great_thing.py add "Write documentation" --priority medium --tags docs
python3 great_thing.py add "Fix critical bug" --priority high --tags bug urgent
python3 great_thing.py add "Refactor code" --priority low --tags refactor

# See all your tasks
python3 great_thing.py list

# Check your progress
python3 great_thing.py stats

# Mark tasks as done
python3 great_thing.py complete 1
```

## Data Storage

Tasks are stored in `~/.great_thing/tasks.json` in JSON format, making them easy to backup or migrate.

## Requirements

- Python 3.6+
- No external dependencies (uses only Python standard library)
