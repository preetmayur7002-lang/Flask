from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Home Page"

@app.route("/student/<name>")
def users(name):
    return f"Welcome {name}"

@app.route("/user/<name>/<course>")
def user(name,course):
    return f"{name} is learing {course}"

if __name__=="__main__":
      app.run(debug=True)