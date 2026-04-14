from flask import Flask,request,redirect,url_for,session

app=Flask(__name__)
app.secret_key="secret123"

users={}

@app.route("/")
def home():
    if "username" in session:
        return f"Hello {session["username"]}! <br><a href='/logout'>Logout</a>"
    return "<a href='/login'>Login</a> | <a href='/register'>Register</a>"

@app.route("/register",methods=["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        
        users[username]=password
        return redirect(url_for("login"))
    
    return """
       <h2> Register</h2>
       <form method="POST">
           <input name="username" placeholder="Username">
           <input name="password" type="password" placeholder="Password">
           <button type="submit">Register</button>
       </form>

  """

@app.route("/login",methods=["GET","POST"])
def login():
 if request.method == "POST":
        username=request.form["username"]
        password=request.form["password"]
        
        if username in users and users[username]==password:
          session["username"]=username
          return redirect(url_for("home"))
        else:
           return "Wrong username or password"
    
 return """
     <h2>Login</h2>
     <form method="POST">
       <input name="username" placeholder="Username">
       <input name="password" type="password" placeholder="Password">
       <button type="submit">Login</button>
     </form>
"""
@app.route("/logout")
def logout():
    session.pop("username",None)
    return redirect(url_for("home"))
if __name__ == "__main__":
    app.run(debug=True)