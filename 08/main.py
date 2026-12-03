from flask import Flask, request, render_template
from datetime import datetime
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


@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "").strip()

    messages = {
        5: "最高の一日になります！何事もうまくいくでしょう。",
        4: "良いことがありそうです。積極的に行動しましょう。",
        3: "平穏な一日です。いつも通りのペースを大切に。",
        2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
        1: "今日は無理をせず、ゆっくり休むのが吉です。"
    }

    # 未入力チェック
    if not name or not birthday_str:
        return render_template('uranai_play.html',
                               rank=1,
                               message="入力不備で占えませんでした",
                               is_error=True)

    # 日付形式チェック＆数値化
    try:
        birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
        birth_int = int(birth_date.strftime("%Y%m%d"))
    except ValueError:
        return render_template('uranai_play.html',
                               rank=1,
                               message="入力不備で占えませんでした",
                               is_error=True)

    # 計算式
    today_int = int(datetime.now().strftime("%Y%m%d"))
    diff = abs(today_int - birth_int)
    index = (diff * len(name)) % 5

    results_table = [5, 1, 3, 2, 4]
    uranai_rank = results_table[index]

    return render_template('uranai_play.html',
                           name=name,
                           birthday=birthday_str,
                           rank=uranai_rank,
                           message=messages[uranai_rank],
                           is_error=False)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)