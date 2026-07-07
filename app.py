from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    # Check credentials
    if username == 'kanecro' and password == 'jaegermaister123':
        return redirect("https://www.instagram.com/godilovemilfs/")
    else:
        return "Invalid credentials. Try again!", 401

if __name__ == '__main__':
    app.run(debug=True)