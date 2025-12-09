from flask import Flask, render_template, request
import oracledb

app = Flask(__name__)

def check_login(username, password):
    try:
        connection = oracledb.connect(
            user="scofield",
            password="turtlecode",
            dsn="localhost/test.turtlecode.com"
        )
        cursor = connection.cursor()

        query = "SELECT * FROM users WHERE username = :username AND password = :password"
        print(query, flush=True)
        cursor.execute(query, {"username": username, "password": password})
        result = cursor.fetchall()
        cursor.close()
        connection.close()

        return len(result) > 0

    except Exception as e:
        return f"Error: {str(e)}"


@app.route("/", methods=["GET", "POST"])
def login():
    message = None

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        result = check_login(username, password)

        if result is True:
            message = "✅ Login successful!"
        elif result is False:
            message = "❌ Login failed."
        else:
            message = result  # error message

    return render_template("login.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)
