import datetime
import random
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "cosmic_secret_key_for_session_flashing"

ZODIAC_SIGNS = {
    "aries": {
        "name_ja": "牡羊座",
        "name_en": "Aries",
        "date_range": "3/21 - 4/19",
        "symbol": "♈",
        "gradient": "linear-gradient(135deg, #ff416c, #ff4b2b)",
        "shadow": "rgba(255, 75, 43, 0.4)"
    },
    "taurus": {
        "name_ja": "牡牛座",
        "name_en": "Taurus",
        "date_range": "4/20 - 5/20",
        "symbol": "♉",
        "gradient": "linear-gradient(135deg, #11998e, #38ef7d)",
        "shadow": "rgba(56, 239, 125, 0.4)"
    },
    "gemini": {
        "name_ja": "双子座",
        "name_en": "Gemini",
        "date_range": "5/21 - 6/21",
        "symbol": "♊",
        "gradient": "linear-gradient(135deg, #00c6ff, #0072ff)",
        "shadow": "rgba(0, 114, 255, 0.4)"
    },
    "cancer": {
        "name_ja": "蟹座",
        "name_en": "Cancer",
        "date_range": "6/22 - 7/22",
        "symbol": "♋",
        "gradient": "linear-gradient(135deg, #5c258d, #4389a2)",
        "shadow": "rgba(92, 37, 141, 0.4)"
    },
    "leo": {
        "name_ja": "獅子座",
        "name_en": "Leo",
        "date_range": "7/23 - 8/22",
        "symbol": "♌",
        "gradient": "linear-gradient(135deg, #f12711, #f5af19)",
        "shadow": "rgba(245, 175, 25, 0.4)"
    },
    "virgo": {
        "name_ja": "乙女座",
        "name_en": "Virgo",
        "date_range": "8/23 - 9/22",
        "symbol": "♍",
        "gradient": "linear-gradient(135deg, #0ba360, #3cba92)",
        "shadow": "rgba(60, 186, 146, 0.4)"
    },
    "libra": {
        "name_ja": "天秤座",
        "name_en": "Libra",
        "date_range": "9/23 - 10/23",
        "symbol": "♎",
        "gradient": "linear-gradient(135deg, #df89b5, #bfd9fe)",
        "shadow": "rgba(223, 137, 181, 0.4)"
    },
    "scorpio": {
        "name_ja": "蠍座",
        "name_en": "Scorpio",
        "date_range": "10/24 - 11/21",
        "symbol": "♏",
        "gradient": "linear-gradient(135deg, #e52d27, #600707)",
        "shadow": "rgba(229, 45, 39, 0.4)"
    },
    "sagittarius": {
        "name_ja": "射手座",
        "name_en": "Sagittarius",
        "date_range": "11/22 - 12/21",
        "symbol": "♐",
        "gradient": "linear-gradient(135deg, #4776e6, #8e54e9)",
        "shadow": "rgba(142, 84, 233, 0.4)"
    },
    "capricorn": {
        "name_ja": "山羊座",
        "name_en": "Capricorn",
        "date_range": "12/22 - 1/19",
        "symbol": "♑",
        "gradient": "linear-gradient(135deg, #141e30, #243b55)",
        "shadow": "rgba(36, 59, 85, 0.4)"
    },
    "aquarius": {
        "name_ja": "水瓶座",
        "name_en": "Aquarius",
        "date_range": "1/20 - 2/18",
        "symbol": "♒",
        "gradient": "linear-gradient(135deg, #00d2ff, #3a7bd5)",
        "shadow": "rgba(58, 123, 213, 0.4)"
    },
    "pisces": {
        "name_ja": "魚座",
        "name_en": "Pisces",
        "date_range": "2/19 - 3/20",
        "symbol": "♓",
        "gradient": "linear-gradient(135deg, #3a7bd5, #3a6073)",
        "shadow": "rgba(58, 96, 115, 0.4)"
    }
}

def get_zodiac_sign(month, day):
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "aries"
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "taurus"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 21):
        return "gemini"
    elif (month == 6 and day >= 22) or (month == 7 and day <= 22):
        return "cancer"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "leo"
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "virgo"
    elif (month == 9 and day >= 23) or (month == 10 and day <= 23):
        return "libra"
    elif (month == 10 and day >= 24) or (month == 11 and day <= 21):
        return "scorpio"
    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "sagittarius"
    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "capricorn"
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "aquarius"
    elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
        return "pisces"
    return None

def generate_fortune(sign_id):
    # Seed generator with the current date + sign name
    today_str = datetime.date.today().strftime("%Y-%m-%d")
    seed_str = f"{today_str}-{sign_id}"
    
    # Create thread-safe / localized random instance
    r = random.Random(seed_str)
    
    love_rating = r.randint(2, 5)
    money_rating = r.randint(2, 5)
    work_rating = r.randint(2, 5)
    health_rating = r.randint(2, 5)
    
    overall_rating = round((love_rating + money_rating + work_rating + health_rating) / 4)
    
    colors = [
        "ゴールド (Gold)", "シルバー (Silver)", "ロイヤルブルー (Royal Blue)", 
        "エメラルドグリーン (Emerald Green)", "ラベンダー (Lavender)", "ルビーレッド (Ruby Red)", 
        "ローズピンク (Rose Pink)", "ミントグリーン (Mint Green)", "スノーホワイト (Snow White)", 
        "ミッドナイトブラック (Midnight Black)", "サフランイエロー (Saffron Yellow)", "コーラルオレンジ (Coral Orange)"
    ]
    items = [
        "お気に入りの本", "アロマキャンドル", "革のキーケース", "ハンカチ", 
        "多機能ペン", "腕時計", "ハーブティー", "ブックマーク", 
        "マグカップ", "小銭入れ", "ポストカード", "ミニ観葉植物"
    ]
    
    fortunes_db = {
        "overall": [
            "今日は新しいことに挑戦するのに最適な一日です。直感を信じて進みましょう。",
            "周囲の人との協調が鍵となる日。感謝の気持ちを言葉に表すと大きな幸運が舞い込みます。",
            "一歩引いて全体を見渡すことで、新しい発見がある穏やかな一日になりそう。焦りは禁物です。",
            "エネルギーに満ちあふれる日。これまでの努力が実を結び、素晴らしい成果を得られる兆しがあります。",
            "少し立ち止まり、心身のメンテナンスを心がけると良い日です。自分をいたわる時間を大切に。",
            "思わぬところからチャンスが舞い込んでくる予感。アンテナを高く張り、軽やかに行動しましょう。",
            "直感が非常に冴え渡る一日。迷ったときは最初のインスピレーションに従うと良い結果になります。",
            "クリエイティブな才能が開花する日。自分のアイデアを恐れずに提案・発信してみましょう。"
        ],
        "love": [
            "素直な気持ちをストレートに伝えることで、相手との距離がぐっと縮まる好機です。",
            "新しい出会いの予感があります。いつもと違うルートやお店に寄ってみると良いでしょう。",
            "思いやりが絆をさらに深める日。大切な人の小さな変化や気遣いに気づいてあげましょう。",
            "自分磨きに時間を使うと、あなたの魅力が一段とアップして多くの注目を集めそうです。",
            "焦りは禁物です。今はじっくりと信頼関係を育む時期。自然体を意識して接してください。",
            "お互いの趣味を共有することで会話が弾み、とても楽しい時間を過ごせるでしょう。"
        ],
        "work": [
            "集中力が抜群に高まる日。たまっているタスクや難しい課題を一気に片付けてしまいましょう。",
            "チームワークが成功をもたらします。人の意見を尊重し、耳を傾ける姿勢が高く評価されます。",
            "細かなチェックを怠らないことで、潜在的なトラブルを未然に防ぎ、信頼を勝ち取ることができます。",
            "リーダーシップを発揮する場面がありそう。自分のビジョンを信じて堂々と行動してください。",
            "デスク周りやPC内のファイルを整理整頓すると、効率がさらにアップし新しいアイデアが浮かびます。",
            "粘り強い取り組みが大きな実を結びます。途中で諦めず最後までやり遂げることが鍵です。"
        ],
        "money": [
            "耳寄りでお得な情報が手に入るかもしれません。ただし、衝動買いには注意してください。",
            "計画的な出費が将来の大きなリターンにつながります。貯蓄や投資計画の見直しも吉です。",
            "欲しかったものが手頃な価格で見つかるなど、小さなお金に関する嬉しいラッキーがあります。",
            "自己投資に最適な日。本やオンライン講座など、知識を得るためのお金は惜しまずに使いましょう。",
            "お財布の整理をしたり、レシートの確認をすると、お金の流れがスムーズになり金運が向上します。",
            "予想外のプチ収入や、人から美味しいものをご馳走してもらえるなどの幸運があるかもしれません。"
        ]
    }
    
    # Selected text
    overall_text = r.choice(fortunes_db["overall"])
    love_text = r.choice(fortunes_db["love"])
    work_text = r.choice(fortunes_db["work"])
    money_text = r.choice(fortunes_db["money"])
    
    # Pick lucky items
    lucky_color = r.choice(colors)
    lucky_item = r.choice(items)
    lucky_number = r.randint(1, 9)
    
    return {
        "overall_rating": overall_rating,
        "love_rating": love_rating,
        "work_rating": work_rating,
        "money_rating": money_rating,
        "health_rating": health_rating,
        "overall_text": overall_text,
        "love_text": love_text,
        "work_text": work_text,
        "money_text": money_text,
        "lucky_color": lucky_color,
        "lucky_item": lucky_item,
        "lucky_number": lucky_number,
    }

@app.route("/")
def index():
    return render_template("index.html", signs=ZODIAC_SIGNS)

@app.route("/fortune/<sign_id>")
def fortune(sign_id):
    if sign_id not in ZODIAC_SIGNS:
        flash("指定された星座は見つかりませんでした。", "error")
        return redirect(url_for("index"))
    
    sign_info = ZODIAC_SIGNS[sign_id]
    fortune_data = generate_fortune(sign_id)
    today = datetime.date.today().strftime("%Y年%m月%d日")
    
    # Render fortune page
    return render_template(
        "fortune.html", 
        sign_id=sign_id, 
        sign=sign_info, 
        fortune=fortune_data, 
        today=today
    )

@app.route("/calculate", methods=["POST"])
def calculate():
    birthday = request.form.get("birthday")
    if not birthday:
        flash("誕生日を入力してください。", "error")
        return redirect(url_for("index"))
    
    try:
        # Expected format YYYY-MM-DD
        date_obj = datetime.datetime.strptime(birthday, "%Y-%m-%d")
        sign_id = get_zodiac_sign(date_obj.month, date_obj.day)
        if sign_id:
            return redirect(url_for("fortune", sign_id=sign_id))
        else:
            flash("正しい誕生日を入力してください。", "error")
            return redirect(url_for("index"))
    except ValueError:
        flash("日付の形式が正しくありません。", "error")
        return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
