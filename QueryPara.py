from flask import Flask,request

app=Flask(__name__)

@app.route("/search")
def search():
    name = request.args.get("name","Guest")
    Course=request.args.get("Course","Unknow")
    return f"{name} is learning {Course}"

if __name__ =="__main__":
    app.run(debug=True)

url type:-http://127.0.0.1:5000/search?name=preet&Course=Bca