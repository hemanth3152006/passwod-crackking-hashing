from flask import Flask, render_template, request
from hashing import hash_password, verify_password

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/hash', methods=['POST'])
def hash_route():
    password = request.form['password']
    hashed_password = hash_password(password)
    return render_template('index.html', hashed_password=hashed_password.hex())

@app.route('/verify', methods=['POST'])
def verify_route():
    hashed_password_hex = request.form['hashed_password']
    password = request.form['password']
    
    try:
        hashed_password = bytes.fromhex(hashed_password_hex)
        is_correct = verify_password(hashed_password, password)
        return render_template('index.html', verification_result=is_correct)
    except (ValueError, TypeError):
        return render_template('index.html', verification_result=False)

if __name__ == "__main__":
    app.run(debug=True)
