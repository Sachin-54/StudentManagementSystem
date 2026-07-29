# 🎓 Student Management System

A web-based **Student Management System** built using **Python, Flask, MySQL, HTML, CSS, and JavaScript**. This application allows users to efficiently manage student records with complete CRUD functionality through a modern, responsive, and glassmorphism-inspired user interface.

---

# ✨ Features

- ➕ Add New Students
- 📋 View All Student Records
- ✏️ Edit Student Details
- 🗑️ Delete Student Records with Confirmation Dialog
- 🔍 Search Students by Name, Email, Phone, or Course
- ✅ Server-side Form Validation
- 🔔 Flash Messages for Success and Error Notifications
- 🎨 Modern Glassmorphism UI
- 📱 Responsive Design

---

# 🛠️ Tech Stack

## Backend

- Python
- Flask

## Frontend

- HTML5
- CSS3
- JavaScript

## Database

- MySQL

## Tools

- VS Code
- Git
- GitHub

---

# 📂 Project Structure

```text
StudentManagementSystem/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── home.png
│   ├── add_student.png
│   ├── students.png
│   ├── edit_student.png
│   └── search.png
│
├── static/
│   └── css/
│       ├── home.css
│       ├── add_student.css
│       ├── students.css
│       └── edit_student.css
│
├── templates/
│   ├── home.html
│   ├── add_student.html
│   ├── students.html
│   └── edit_student.html
│
└── venv/
```

---

# 📸 Screenshots

## 🏠 Home Page

![Home](screenshots/home.png)

---

## ➕ Add Student

![Add Student](screenshots/add_student.png)

---

## 📋 Student Records

![Students](screenshots/students.png)

---

## ✏️ Edit Student

![Edit Student](screenshots/edit_student.png)

---

## 🔍 Search Student

![Search Student](screenshots/search.png)

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/<your-github-username>/StudentManagementSystem.git
```

---

## 2. Navigate to the Project

```bash
cd StudentManagementSystem
```

---

## 3. Create a Virtual Environment

```bash
python -m venv venv
```

---

## 4. Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

---

## 5. Install Required Packages

```bash
pip install -r requirements.txt
```

---

# 🗄️ Database Setup

### Step 1: Open MySQL Workbench

Launch **MySQL Workbench** and connect to your local MySQL server.

---

### Step 2: Create a Database

Execute the following SQL command:

```sql
CREATE DATABASE student_management;
```

---

### Step 3: Select the Database

```sql
USE student_management;
```

---

### Step 4: Create the Students Table

Run the following SQL query:

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender VARCHAR(20) NOT NULL,
    course VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL
);
```

---

### Step 5: Update Database Credentials

Open the **database.py** file.

Update the following values according to your MySQL configuration.

```python
host = "localhost"
user = "root"
password = "your_password"
database = "student_management"
```

Replace:

- `your_password` with your MySQL password.
- `student_management` if you used a different database name.

---

# ▶️ Run the Application

Start the Flask server.

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# 🚀 Future Improvements

- User Authentication
- Student Profile Photos
- Pagination
- Export Data to Excel
- Export Data to PDF
- Dashboard with Statistics
- Attendance Management
- Student Performance Tracking

---

# 👨‍💻 Author

**Sachin I**

GitHub:
https://github.com/Sachin-54

LinkedIn:
https://www.linkedin.com/in/sachin-i-a3104331b

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Thank you for visiting this repository!