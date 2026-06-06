from flask import Flask, render_template, request
from models.query_generator import generate_sql

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():

    sql_query = ""

    if request.method == "POST":

        user_input = request.form["question"]

        sql_query = generate_sql(user_input)

    return render_template(
        "index.html",
        sql_query=sql_query
    )

if __name__ == "__main__":
    app.run(debug=True)