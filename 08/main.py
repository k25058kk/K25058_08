from flask import Flask, request, render_template
import random

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/janken')
def janken():
    return render_template('janken_form.html')


@app.route('/janken/play', methods=["POST"])
def janken_play():
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    hand = request.form.get("hand", None)
    is_settai = bool(request.form.get("is_settai"))

    if is_settai:
        if hand is None:
            hand = "rock"
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        else:
            cpu = "rock"
    else:
        cpu = random.choice(["rock", "scissor", "paper"])

    is_win = False
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)