from flask import Flask, render_template, jsonify
from Sacha import talk

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/start_talking', methods=['GET'])
def start_talking():
    talk()  # Call the talk function from Sacha.py
    return jsonify({'message': 'Talking started'})  # Return a response (optional)

if __name__ == '__main__':
    app.run(debug=True)