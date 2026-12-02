# CLI Task & Bug Tracker (JSON Persistence)

A Python command-line task management utility featuring persistent JSON storage, custom exception handling, input validation, and Pytest unit tests.

## Key Features
* **CRUD Operations:** Add new tasks, view pending tasks, and mark tasks as completed through an interactive menu.
* **JSON Data Persistence:** Automatically saves and loads task records using Python's `json` and `os` modules.
* **Custom Exception Handling:** Defines `TaskNotFoundError` alongside `try-except` blocks to gracefully handle invalid task IDs and empty inputs.
* **Automated Testing:** Uses Pytest fixtures (`tmp_path`) to test task creation, completion, and exception handling without modifying live data.

## Tech Stack
* **Language:** Python 3.x
* **Testing:** Pytest
* **Tools:** PyCharm, Git, GitHub

## How to Run & Test
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd python-json-task-tracker
   ```
2. **Install Pytest:**
   ```bash
   pip install pytest
   ```
3. **Run the program:**
   ```bash
   python tracker.py
   ```
4. **Run unit tests:**
   ```bash
   pytest -v
   ```
