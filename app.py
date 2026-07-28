from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection
import re

app = Flask(__name__)

app.secret_key = "student_management_secret"

@app.route("/")
def home():
    connection = get_connection()
    if connection:
        connection.close()

    return render_template("home.html")


@app.route("/add_student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"].strip()
        age = request.form["age"]
        gender = request.form["gender"]
        department = request.form["department"]
        email = request.form["email"].strip()
        phone = request.form["phone"].strip()


        # Name Validation
        if len(name) < 3:
            flash("Name must be at least 3 characters long.", "danger")
            return redirect(url_for("add_student"))

        # Age Validation
        try:
            age = int(age)

        except ValueError:
            flash("Age must be a valid number.", "danger")
            return redirect(url_for("add_student"))

        if age < 1 or age > 100:
            flash("Age must be between 1 and 100.", "danger")
            return redirect(url_for("add_student"))

        # Email Validation
        email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

        if not re.match(email_pattern, email):
            flash("Please enter a valid email address.", "danger")
            return redirect(url_for("add_student"))

        # Phone Validation
        if not re.fullmatch(r"\d{10}", phone):
            flash("Phone number must contain exactly 10 digits.", "danger")
            return redirect(url_for("add_student"))


        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO students
        (name, age, gender, department, email, phone)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (name, age, gender, department, email, phone)

        cursor.execute(query, values)

        connection.commit()

        cursor.close()
        connection.close()

        flash("Student added successfully!", "success")

        return redirect(url_for("add_student"))


    return render_template("add_student.html")


@app.route("/students")
def display_students():

    search = request.args.get("search", "")

    connection = get_connection()
    cursor = connection.cursor()

    if search:
        query = """
        SELECT * FROM students
        WHERE name LIKE %s
           OR email LIKE %s
           OR phone LIKE %s;
        """

        value = f"%{search}%"

        cursor.execute(query, (value, value, value))

    else:
        query = "SELECT * FROM students;"
        cursor.execute(query)

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "students.html",
        students=students,
        search=search
    )

@app.route("/edit_student/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        department = request.form["department"]
        email = request.form["email"]
        phone = request.form["phone"]

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            UPDATE students
            SET
                name = %s,
                age = %s,
                gender = %s,
                department = %s,
                email = %s,
                phone = %s
            WHERE id = %s
        """

        cursor.execute(
            query,
            (name, age, gender, department, email, phone, id)
        )

        connection.commit()

        cursor.close()
        connection.close()

        flash("Student updated successfully!", "success")

        return redirect(url_for("display_students"))

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students WHERE id = %s", (id,))
    student = cursor.fetchone()

    cursor.close()
    connection.close()

    return render_template("edit_student.html", student=student)

@app.route("/delete_student/<int:id>")
def delete_student(id):

    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (id,))

    connection.commit()

    cursor.close()
    connection.close()

    flash("Student deleted successfully!", "success")

    return redirect(url_for("display_students"))

if __name__ == "__main__":
    app.run(debug=True)