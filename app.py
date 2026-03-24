from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Name: Megh Bari <br> AppID: 12345 <br> Hobby: Cricket"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)