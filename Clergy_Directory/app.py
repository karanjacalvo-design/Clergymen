from flask import Flask, render_template, request, jsonify, redirect, url_for,flash
from database import get_all_clergy, add_clergy_member

app = Flask(__name__)
app.secret_key = 'your_secret_key-here'

@app.route('/')
def home():
    clergy = get_all_clergy()
    return render_template('index.html', clergy=clergy)

@app.route('/add', methods=['GET', 'POST'])
def add_clergy():
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        church = request.form['church']
        email = request.form['email']
        phone = request.form['phone']
        
        # Save to database
        add_clergy_member(name, church, email, phone)
        
        return redirect('/')
    
    return render_template('add.html')

@app.route('/api/clergy')
def get_clergy_api():
    clergy = get_all_clergy()
    return jsonify(clergy)

if __name__ == '__main__':
    app.run(debug=True)