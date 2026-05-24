from flask import Flask, render_template, request
from quotes import quotes

app = Flask(__name__)


def get_quote(mood: str) -> str:
    """
    Return quote based on mood.
    """

    return quotes.get(
        mood.lower(),
        "Stay positive!"
    )


@app.route('/', methods=['GET', 'POST'])
def home():

    quote = ""
    error = ""

    if request.method == 'POST':

        mood = request.form.get(
            'mood',
            ''
        ).strip()

        if not mood:

            error = "Please select a mood."

        else:

            quote = get_quote(mood)

    return render_template(
        'index.html',
        quote=quote,
        error=error
    )


if __name__ == '__main__':
    app.run(debug=True)