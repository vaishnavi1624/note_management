# importing required modueles
from flask import Flask, render_template, redirect, request,url_for, session
import random
from database.tables import create_tables
from database.utility import addUser
from database.utility import checkUserStatus, getPasswordFromDB

app = Flask(__name__)
app.secret_key = "srinubabu@123"
#home route

users = {
    '123':'123',
    '124':'124'
}
@app.route('/')
def home():
    return render_template('home.html')

#login route
@app.route('/login', methods=['GET',"POST"])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if checkUserStatus(username=username):
            if getPasswordFromDB(username=username) == password:
                session['username'] = username
                return redirect(url_for('dashboard'))
            return render_template('login.html',msg = "Invalid credenticalis")

        return render_template('login.html',msg = "username not found")

    return render_template('login.html')

# register route
@app.route('/register', methods=['GET',"POST"])
def register():
    if request.method == 'POST':
        session['username'] = request.form['username']
        session['password'] = request.form['password']
        session['email'] = request.form['email']
        
        # generate otp
        otp = random.randint(1000, 9999)
        session['otp'] = otp
        # otp send via email

        print('------------Assume like this otp came \
              via email:',otp) 
        return redirect(url_for('verifyOTP'))
        
    return render_template('register.html')

# verifyOTP route
@app.route("/register/verifyotp", methods=['GET','POST'])
def verifyOTP():
    if request.method == "POST":
        entered_otp = int(request.form['otp'])
        # verify otp
        if entered_otp == session['otp']:
            # add new user to table
            add_user = addUser(
                username=session['username'],
                email= session['email'],
                password=session['password']
            )
            
            if add_user==True:
                
                session.pop('username')
                session.pop('email')
                session.pop('password')
                session.pop('otp')

            
                return render_template('login.html', msg ='User registred successfully')
        return redirect(url_for("verifyOTP", msg ='In valid otp'))
        

    return render_template('verifyotp.html')

#dashboard route
@app.route('/dashboard')
def dashboard():
    return "user in dashboard page"


if __name__ == '__main__':
    create_tables()
    app.run(debug = True, port =5004 )