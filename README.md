# WorkSphere – Task Management System

WorkSphere is a modern and responsive task management web application built with Python and Flask. It helps users organize tasks, manage priorities, track progress, and maintain a productive workspace.

## Features

- Modern and responsive dashboard
- Create new tasks
- Edit existing tasks
- Delete tasks
- Task categories
- Priority management (Low, Medium, High)
- Task status tracking (Pending, In Progress, Completed)
- Due date management
- Dashboard statistics
- Search and status filtering
- SQLite database integration
- Form validation

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript

## Project Structure

```text
WorkSphere/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── database/
│   └── worksphere.db
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    ├── index.html
    ├── add_task.html
    └── edit_task.html
```

## Installation and Setup

1. Clone the repository:

   `git clone https://github.com/thallajashwanthsai-a11y/WorkSphere.git`

2. Open the project folder:

   `cd WorkSphere`

3. Create a virtual environment:

   `python -m venv .venv`

4. Activate the environment:

   `.\.venv\Scripts\Activate.ps1`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Run the application:

   `python app.py`

The application will open in Google Chrome at:

`http://127.0.0.1:5000`

## Database

WorkSphere uses SQLite to store task information, including titles, descriptions, categories, priorities, statuses, due dates, and creation dates.

## Author

**Jashwanth Sai**

GitHub: https://github.com/thallajashwanthsai-a11y