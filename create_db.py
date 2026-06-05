# функція для ініціалізації бази даних та додавання даних
def create_db():
    from app import app
    from models import db, B, Main

    with app.app_context():
        # db.drop_all() # видаляє всі таблиці (для навчання)
        db.create_all()  # створює заново
        if not B.query.first(): 
            b1 = B(name="Замовлення", description="Замовити для виготовлення одягу",
                                image="images/1.jpg")
            b2 = B(name="Ремонт", description="Ремонт одягу",
                                image="images/2.jpg")
            db.session.add_all([b1, b2])
        if not Main.query.first():
            main1 = Main(name="Штани", image="images/3.jpg" )
            main2 = Main(name="Куртка", image="images/4.jpg")
            main3 = Main(name="Футболка", image="images/5.jpg")
            main4 = Main(name="Сумка", image="images/6.jpg")

        db.session.add_all([main1, main2, main3, main4])



        db.session.commit()

if __name__ == '__main__':
    create_db()
    print("Базу даних успішно ініціалізовано!")

