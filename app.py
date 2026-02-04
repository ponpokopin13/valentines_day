from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "valentine_secret"

questions = [
    {
        "question": "When did we first go out for our  date? 🍛",
        "options": ["16-feb", "11-feb", "never?", "You tell me"],
        "answer": "16-feb"
    },
    {
        "question": "When was our first kiss? 💋",
        "options": ["Before I expected", "When the stars aligned ", "I forgot ", "when we fell in love"],
        "answer": "When the stars aligned "
    },
    {
        "question": "Do I , ruksana make you feel loved enough? 💖(apart from the tantrums)",
        "options": ["Every single sec", "Every single day", "not enough", "loved what is it?"],
        "answer": "Every single sec"
    },
    {
        "question": "Who fell first? ",
        "options": ["Me", "You", "Both", "It was destiny"],
        "answer": "It was destiny"
    },
    {
        "question": "What do we fight about the most? ",
        "options": ["stupid stuff", "reassurances", "Attention", "what is fight? we dont fight"],
        "answer": "what is fight? we dont fight"
    },
    {
        "question": "Do you think i will be always with you? even when on the days i find u annoying",
        "options": ["yes", "YESS", "ALWAYS", "always"],
        "answer": "ALWAYS"
    },
    {
        "question": "What’s my love language? 💌",
        "options": ["Time", "Effort", "Reassurance", "All of them"],
        "answer": "All of them"
    },
    {
        "question": "What makes us ‘us’? 🫶",
        "options": ["our black and white colour skin", "ruksanas humour sense and ayaans no humour sense", "chi dumb ass questions ", "how we find our way to eachother all the time"],
        "answer": "how we find our way to eachother all the time"
    },
    {
        "question": "what do u like about me?",
        "options": ["humour", "nothing nigga i dont like this dumb bitch", "her black skin", "ruksana"],
        "answer": "ruksana"
    },
    {
        "question": "Do you choose me — every day? ❤️",
        "options": ["Yes", "Always", "Without thinking", "Forever"],
        "answer": "Forever"
    }
]

@app.route("/")
def welcome():
    session["score"] = 0
    session["qno"] = 0
    return render_template("welcome.html")

@app.route("/question", methods=["GET", "POST"])
def question():
    qno = session["qno"]

    if request.method == "POST":
        chosen = request.form.get("option")
        if chosen == questions[qno]["answer"]:
            session["score"] += 1
        session["qno"] += 1
        return redirect(url_for("question"))

    if qno >= len(questions):
        return redirect(url_for("result"))

    return render_template("question.html",
                           q=questions[qno],
                           qno=qno + 1,
                           total=len(questions))

@app.route("/result")
def result():
    return render_template("result.html",
                           score=session["score"],
                           total=len(questions))

@app.route("/final")
def final():
    return render_template("final.html")

@app.route("/goodboy")
def goodboy():
    return render_template("goodboy.html")

if __name__ == "__main__":
    app.run(debug=True)
