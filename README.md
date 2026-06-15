# Project Management CLI Tool

## Overview

The Project Management CLI Tool is a Python command-line application that allows administrators to manage users, projects, and tasks.

The application demonstrates Object-Oriented Programming (OOP), command-line interfaces using `argparse`, JSON file persistence, and modular Python project structure.

## Features

* Create and manage users
* Create projects assigned to users
* Add tasks to projects
* Mark tasks as completed
* Store data locally using JSON files
* CLI commands with argument validation
* Modular structure using classes and services

## Technologies Used

* Python 3.10+
* argparse (CLI management)
* JSON (data storage)
* rich (CLI output formatting)

## Project Structure

```
project-management-cli/

├── main.py                 # CLI entry point

├── cli/
│   └── commands.py         # CLI command definitions

├── models/
│   ├── user.py             # User class
│   ├── project.py          # Project class
│   └── task.py             # Task class

├── services/
│   ├── manager.py          # Application logic
│   └── storage.py          # JSON file handling

├── data/
│   └── database.json       # Saved application data

├── tests/                  # Unit tests

├── requirements.txt        # Dependencies
```

## Installation

Clone the repository:

```bash
git clone <your-github-repository-link>
```

Navigate into the project:

```bash
cd project-management-cli
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Run:

```bash
python3 main.py
```

The CLI supports the following commands.

---

# CLI Commands

## Add User

Creates a new user.

Command:

```bash
python3 main.py add-user Isaac isaac@email.com
```

Example output:

```json
{
"id":1,
"name":"Isaac",
"email":"isaac@email.com"
}
```

---

## Add Project

Creates a project and assigns it to a user.

Command:

```bash
python3 main.py add-project --title "CLI Tool" --user 1
```

Arguments:

* `--title` = project name
* `--user` = user ID

---

## Add Task

Adds a task to a project.

Command:

```bash
python3 main.py add-task --project 1 --title "Implement login"
```

Arguments:

* `--project` = project ID
* `--title` = task name

---

## Complete Task

Marks a task as completed.

Command:

```bash
python3 main.py complete-task 1
```

Example output:

```
Task completed
```

---

# Data Persistence

The application saves information inside:

```
data/database.json
```

The JSON file stores:

* Users
* Projects
* Tasks

Data remains available after closing the program.

# Testing

Run tests using:

```bash
pytest
```

Tests verify:

* User creation
* Project creation
* Task creation
* Task completion

# Future Improvements

Possible improvements:
* Add task search functionality
* Add user authentication
* Add database support

# Author
ISAAC KANYUA - Created this as part of a Python Object-Oriented Programming project for Moringa School.
