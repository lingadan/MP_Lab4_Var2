from datetime import date

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.database import Base, engine, SessionLocal
from backend.app.models import Product, Customer, Order, OrderItem, StatusEnum
from backend.app.routes import router

app = FastAPI()
app.include_router(router)

origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:8080",
    "http://localhost:8080",
    "null",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def seed_data():
    db = SessionLocal()

    if db.query(Product).count() == 0:
        products = [
            Product(name="Умная колонка «Arianna»", price=4990, category="Аудио"),
            Product(name="Робот-пылесос CleanBot X5", price=21500, category="Уборка"),
            Product(name="Светодиодная лента RGB 5м", price=1250, category="Освещение"),
            Product(name="Умная розетка Wi-Fi (2 шт)", price=890, category="Электрика"),
            Product(name="Электронная книга «Libra 2»", price=13990, category="Электроника"),
            Product(name="Беспроводная зарядная станция 3 в 1", price=2790, category="Аксессуары"),
            Product(name="Датчик протечки воды Neo", price=1190, category="Безопасность"),
            Product(name="Умная камера видеонаблюдения 2K", price=4490, category="Безопасность"),
            Product(name="Термостат программируемый", price=3590, category="Климат"),
            Product(name="Смарт-часы FitSphere", price=8990, category="Носимые устройства"),
        ]
        db.add_all(products)
        db.commit()

    # Клиенты
    if db.query(Customer).count() == 0:
        customers = [
            Customer(full_name="Анна Петрова", email="anna.p@mail.ru", phone="+7 912 123-45-67", city="Москва"),
            Customer(full_name="Игорь Смирнов", email="i.smirnov@ya.ru", phone="+7 921 987-65-43",
                     city="Санкт-Петербург"),
            Customer(full_name="Елена Козлова", email="elena.k@bk.ru", phone="+7 922 555-77-22", city="Казань"),
            Customer(full_name="Дмитрий Львов", email="dima_lvov@gmail.com", phone="+7 918 333-44-55",
                     city="Ростов-на-Дону"),
            Customer(full_name="Ольга Морозова", email="olga.moroz@list.ru", phone="+7 903 666-88-99",
                     city="Новосибирск"),
        ]
        db.add_all(customers)
        db.commit()

    # Заказы (основные записи)
    if db.query(Order).count() == 0:
        # Предварительно получим клиентов по email (удобнее, чем по id вручную)
        anna = db.query(Customer).filter_by(email="anna.p@mail.ru").first()
        igor = db.query(Customer).filter_by(email="i.smirnov@ya.ru").first()
        elena = db.query(Customer).filter_by(email="elena.k@bk.ru").first()
        dmitry = db.query(Customer).filter_by(email="dima_lvov@gmail.com").first()
        olga = db.query(Customer).filter_by(email="olga.moroz@list.ru").first()

        orders_data = [
            (1001, anna.id, date(2026, 3, 10), 6770, StatusEnum.delivered),
            (1002, igor.id, date(2026, 3, 12), 22690, StatusEnum.in_transit),
            (1003, elena.id, date(2026, 3, 15), 5290, StatusEnum.paid),
            (1004, dmitry.id, date(2026, 3, 18), 13480, StatusEnum.assembled),
            (1005, olga.id, date(2026, 3, 20), 13990, StatusEnum.delivered),
            (1006, anna.id, date(2026, 3, 22), 4035, StatusEnum.cancelled),
            (1007, igor.id, date(2026, 3, 25), 17980, StatusEnum.processing),
            (1008, elena.id, date(2026, 3, 27), 23880, StatusEnum.delivered),
        ]
        orders = [Order(id=order_id, customer_id=cust_id, order_date=dt, total=total, status=status)
                  for order_id, cust_id, dt, total, status in orders_data]
        db.add_all(orders)
        db.commit()

    # Пункты заказов (OrderItem) – связываем с заказами по их номеру
    if db.query(OrderItem).count() == 0:
        # Словарь: номер заказа -> объект Order
        order_by_number = {order.id: order for order in db.query(Order).all()}

        items = [
            OrderItem(order_id=order_by_number[1001].id, product_name="Умная колонка «Arianna»", quantity=1,
                      price_per_unit=4990),
            OrderItem(order_id=order_by_number[1001].id, product_name="Умная розетка Wi-Fi (2 шт)", quantity=2,
                      price_per_unit=890),
            OrderItem(order_id=order_by_number[1002].id, product_name="Робот-пылесос CleanBot X5", quantity=1,
                      price_per_unit=21500),
            OrderItem(order_id=order_by_number[1002].id, product_name="Датчик протечки воды Neo", quantity=1,
                      price_per_unit=1190),
            OrderItem(order_id=order_by_number[1003].id, product_name="Светодиодная лента RGB 5м", quantity=2,
                      price_per_unit=1250),
            OrderItem(order_id=order_by_number[1003].id, product_name="Беспроводная зарядная станция 3 в 1", quantity=1,
                      price_per_unit=2790),
            OrderItem(order_id=order_by_number[1004].id, product_name="Умная камера видеонаблюдения 2K", quantity=1,
                      price_per_unit=4490),
            OrderItem(order_id=order_by_number[1004].id, product_name="Смарт-часы FitSphere", quantity=1,
                      price_per_unit=8990),
            OrderItem(order_id=order_by_number[1005].id, product_name="Электронная книга «Libra 2»", quantity=1,
                      price_per_unit=13990),
            OrderItem(order_id=order_by_number[1006].id, product_name="Термостат программируемый", quantity=1,
                      price_per_unit=3590),
            OrderItem(order_id=order_by_number[1006].id, product_name="Умная розетка Wi-Fi (2 шт)", quantity=1,
                      price_per_unit=445),  # цена со скидкой? в примере 445
            OrderItem(order_id=order_by_number[1007].id, product_name="Смарт-часы FitSphere", quantity=2,
                      price_per_unit=8990),
            OrderItem(order_id=order_by_number[1008].id, product_name="Робот-пылесос CleanBot X5", quantity=1,
                      price_per_unit=21500),
            OrderItem(order_id=order_by_number[1008].id, product_name="Датчик протечки воды Neo", quantity=2,
                      price_per_unit=1190),
        ]
        db.add_all(items)
        db.commit()

    db.close()

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    seed_data()
