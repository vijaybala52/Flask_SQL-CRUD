from flask import Flask,render_template,request,url_for,redirect
import mysql.connector
app = Flask(__name__)
db = mysql.connector.connect(
    host = "localhost",
    port = 3306,
    user = "root",
    database = "curd",
    password = "root")

@app.route("/")
def home():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    res = cursor.fetchall()
    return  render_template ("home.html",datas = res)

@app.route('/AddUsers',methods = ['GET','POST'])
def adduser():
    cursor = db.cursor(dictionary=True)
    if request.method == 'POST':
        Name = request.form['name']
        Age  = request.form['age']
        City = request.form['city']
        
        sql = 'insert into users (NAME,AGE,CITY) Value (%s,%s,%s)'
        cursor.execute(sql,[Name,Age,City])
        db.commit()
        cursor.close()
        return redirect (url_for("home"))
    return render_template ("adduser.html")

@app.route("/Edituser/<string:id>",methods =['GET','POST'])
def edituser(id):
    cursor = db.cursor(dictionary=True)
    if request.method == "POST":
        name = request.form['name']
        age  = request.form['age']
        city = request.form['city']
        
        sql = "update users set NAME =%s,AGE= %s,CITY = %s where ID = %s"
        cursor.execute(sql,[name,age,city,id])
        db.commit()
        cursor.close()
        
        return redirect(url_for("home"))
        cursor = db.cursor(dictionary=True)
    sql = "select * from users where ID = %s"
    cursor.execute(sql,[id])
    res = cursor.fetchone()
    return render_template ("edituser.html",datas = res)
@app.route("/Delete/<string:id>",methods = ['GET','POST'])
def delete(id):
    cursor = db.cursor(dictionary=True)
    sql = " delete from users where ID = %s"
    cursor.execute(sql,[id])
    db.commit()
    cursor.close()
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)