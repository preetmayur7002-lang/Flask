from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Home Page"

@app.route("/users")
def users():
    return "Welcome to User Page"

@app.route("/user/<name>")
def user(name):
    return f"welcome {name}"

if __name__=="__main__":
      app.run(debug=True)