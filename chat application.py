from flask import Flask,render_template,request

app=Flask(__name__)

messages=[]

@app.routr("/",methods=["GET","POST"])
def chat():
    if request.method=="POST":
        msg=request.form["message"]
        messages.append(msg)

    return render_template("chat.html",
messages=messages)

if __name__=="__main__":
    app.run(debug=True)
