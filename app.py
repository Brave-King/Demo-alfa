from flask import Flask
app = Flask(__name__)

@app.route('/')
def hola_mundo():
    return "¡Hola desde mi app en Heroku!"

if __name__ == '__main__':
    app.run()