from flask import Flask, render_template, request, redirect, url_for
from database import get_connection

app = Flask(__name__)

@app.route("/")
def home():
    connection = get_connection()
    if connection:
        connection.close()

    return render_template("home.html")


@app.route("/add_student", methods=["GET", "POST"])
def add_student():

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
        INSERT INTO students
        (name, age, gender, department, email, phone)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (name, age, gender, department, email, phone)

        cursor.execute(query, values)

        connection.commit()

        cursor.close()
        connection.close()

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

    return redirect(url_for("display_students"))

if __name__ == "__main__":
    app.run(debug=True)