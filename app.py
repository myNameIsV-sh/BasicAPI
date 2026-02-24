from flask import Flask, jsonify

app = Flask(__name__)

@app.get('/users')
def get_users():
    return jsonify([u.to_dict() for u in users_db])