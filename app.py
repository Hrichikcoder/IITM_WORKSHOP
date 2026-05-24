from flask import Flask, render_template, request
from quotes import quotes

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    quote = ""

    if request.method == 'POST':
        mood = request.form['mood']
        quote = quotes.get(mood, "Stay positive!")

    return render_template(
        'index.html',
        quote=quote
    )


if __name__ == '__main__':
    app.run(debug=True)