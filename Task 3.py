from flask import Flask, render_template, request, session
from textblob import TextBlob

app = Flask(__name__)
app.secret_key = "secret123"  # needed for history storage

def analyze_sentiment(text):
    analysis = TextBlob(text)
    
    polarity = analysis.sentiment.polarity
    subjectivity = analysis.sentiment.subjectivity

    if polarity > 0:
        sentiment = "Positive 😊"
        color = "green"
    elif polarity < 0:
        sentiment = "Negative 😞"
        color = "red"
    else:
        sentiment = "Neutral 😐"
        color = "gray"

    return sentiment, polarity, subjectivity, color


@app.route('/', methods=['GET', 'POST'])
def home():
    sentiment = ""
    polarity = ""
    subjectivity = ""
    color = ""

    if "history" not in session:
        session["history"] = []

    if request.method == 'POST':
        user_input = request.form['text']
        sentiment, polarity, subjectivity, color = analyze_sentiment(user_input)

        # Save history
        session["history"].append({
            "text": user_input,
            "sentiment": sentiment
        })
        session.modified = True

    return render_template('index.html',
                           sentiment=sentiment,
                           polarity=polarity,
                           subjectivity=subjectivity,
                           color=color,
                           history=session["history"])


if __name__ == '__main__':
    app.run(debug=True)
