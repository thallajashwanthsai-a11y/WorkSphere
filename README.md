# WorkSphere – Task Management System

<p align="center">
  <strong>Stay focused. Get things done.</strong>
</p>

<p align="center">
  A modern, responsive task management web application built with Python and Flask.
</p>

---

## About the Project

WorkSphere is a task management application designed to help users organize their daily activities, manage priorities, and track task progress through a clean and modern dashboard.

It combines Flask backend functionality, SQLite database integration, and a responsive frontend to provide a simple workspace for managing tasks.

## Screenshots

### Dashboard
![WorkSphere Dashboard](screenshots/dashboard.png)

### Create New Task
![Create Task](screenshots/add-task.png)

### Edit Task
![Edit Task](screenshots/edit-task.png)

## Features

- Modern and responsive dashboard.
- Create, edit, and delete tasks.
- Organize tasks by category.
- Set task priorities: Low, Medium, and High.
- Track task status: Pending, In Progress, and Completed.
- Set due dates for tasks.
- Dashboard statistics.
- Search tasks by title or category.
- Filter tasks by status.
- SQLite database integration.
- Client-side form validation.
- Automatic browser launch when starting the application.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML5 | Page structure |
| CSS3 | Styling and responsive layout |
| JavaScript | Client-side interactions |

## Project Structure

```text
WorkSphere/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── database/
│   └── worksphere.db
│
├── screenshots/
│   ├── dashboard.png
│   ├── add-task.png
│   └── edit-task.png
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

### 1. Clone the Repository

```bash
git clone https://github.com/thallajashwanthsai-a11y/WorkSphere.git
```

### 2. Navigate to the Project Folder

```bash
cd WorkSphere
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

The application will open in Google Chrome at:

**http://127.0.0.1:5000**

## Database

WorkSphere uses SQLite to store task information, including:

- Task title
- Description
- Category
- Priority
- Status
- Due date
- Creation date

The database is initialized automatically when the application starts.

## Future Improvements

- User authentication.
- Multiple workspace support.
- Task reminders and notifications.

## Author

**Jashwanth Sai**

GitHub: [thallajashwanthsai-a11y](https://github.com/thallajashwanthsai-a11y)

## License

This project is created for educational purposes as part of the Vinix Technologies Python Development Virtual Internship.