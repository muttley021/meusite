from flask import Flask, render_template, url_for

app = Flask(__name__, static_folder='static', template_folder='templates')

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    # Em produção o gunicorn será usado; isso é só para dev local
    app.run(host='0.0.0.0', port=5000, debug=True)
