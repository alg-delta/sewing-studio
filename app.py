# app.py
from flask import Flask, render_template, redirect, url_for, session, request
from create_db import create_db
from models import db, B, Main


app = Flask(__name__)

# --- КОНФІГУРАЦІЯ FLASK ---
app.config['SECRET_KEY'] = 'your_super_secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


# --- МАРШРУТИ (ROUTES) ---

@app.route('/')
def home():
    """
    Головна сторінка додатку.
    """
    return render_template('index.html')

@app.route('/step1', methods=["GET", "POST"])
def step1():
    if request.method == "POST":
        b_id = request.form.get("b")
        session["b_id"] = int(b_id)
        #print(session)
        if b_id == "1":
            return redirect(url_for("step2"))
        if b_id == "2":
            return redirect(url_for("step21"))


    session.clear()  # очищаємо session
    bs = B.query.all()
    return render_template('step1.html', bs=bs)

@app.route('/step2', methods=["GET", "POST"])
def step2():
    if "b_id" not in session:
        return redirect(url_for("step1"))
    # post коли натиснули кнопку далі
    if request.method == "POST":
        main_id = request.form.get("main")
        session["main_id"] = int(main_id)
        return redirect(url_for("step3"))

    selected_main_id = session.get("main.id")
    mains = Main.query.all()
    return render_template('step2.html', mains=mains, selected_main_id= selected_main_id)

@app.route('/step21', methods=["GET", "POST"])
def step21():
    if "b_id" not in session:
        return redirect(url_for("step1"))
    # post коли натиснули кнопку далі
    if request.method == "POST":
        main_id = request.form.get("main")
        session["main_id"] = int(main_id)

        return redirect(url_for("step3"))

    selected_main_id = session.get("main.id")
    mains = Main.query.all()
    return render_template('step21.html', mains=mains, selected_main_id= selected_main_id)



@app.route('/step3', methods=["GET", "POST"])
def step3():
    b_id = session.get("b_id")
    if "main_id" not in session:
        if b_id == 1:
            return redirect(url_for("step2"))
        if b_id == 2:
            return redirect(url_for("step21"))

    if request.method == "POST":
        name = request.form.get("name")
        session["name"] = name
        comment = request.form.get("comment")
        session["comment"] = comment
        phone = request.form.get("phone")
        session["phone"] = phone

        if b_id == 1:
            return redirect(url_for("thank_you"))
        if b_id == 2:
            return redirect(url_for("step4"))



    name = session.get("name", "Не вказано")
    phone = session.get("phone", "Не вказано")
    comment= session.get("comment", "Не вказано")
    db_id= session.get("db_id")
    main_id = session.get("main_id")
    main = Main.query.get(main_id)


    return render_template("step3.html", name=name, phone=phone, comment=comment, main=main, db=db, db_id=db_id)

@app.route('/thank_you', methods=["GET", "POST"])
def thank_you():
    return render_template("thank_you.html")

@app.route('/step4', methods=["GET", "POST"])
def step4():
    #Зберігаємо замовлення в базу даних
    session.clear()
    return render_template("step4.html")



# --- ЗАПУСК ДОДАТКА ---
if __name__ == '__main__':
    # create_db()
    app.run(debug=True)
