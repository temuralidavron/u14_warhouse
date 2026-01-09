from cats import Category
from user import User
from product import Product
from order import Order
from warehouse import *
PAROL='1234'

cats = []

def start_project():
    while True:
        print("""
        0 exit
        1 register
        2 for admin
        3 view warehouse
        4 order products

        """)
        user = int(input("Tanlang"))
        if user == 0:
            break
        if user == 1:
            id = int(input("idingizni yozing:"))
            username = input(f"{id} kompaniyangizni yozing:")
            balance = input(f"{username} balanceni yozing:")
            user = User(id, username, balance)
            print(f"{username.upper()} kompaniyasi royxatga olindi")
            print(user.get_info())
        elif user == 2:
            parol = input("Sirli parolni yoz:")
            if parol == PAROL:
                print("""
                0 exit
                1 add cat
                2 add product
                3 add cat in warehouse

                """)
                admin = int(input("tanlang:"))
                if admin == 0:
                    break
                elif admin == 1:
                    id = int(input("id yozing"))
                    title = input("title yozing")
                    cat = Category(id, title)
                    cats.append(cat)

                elif admin == 2:
                    for c in cats:
                        print(c.get_title())
                    id = int(input("id yozing"))
                    title = input("title")
                    cat_id = int(input("cat_id yozing"))
                    price = int(input("price yozing"))
                    quantity = int(input("miqdor"))
                    ulchovi = input("olchovi")
                    for i in cats:
                        if cat_id == i.id:
                            product = Product(id, title, cat_id, price, quantity, ulchovi)
                            print(product.get_info())
                elif admin == 3:
                    admin_answer = input("Jamisini omborga qoshamizmi")
                    if admin_answer == 'ha':
                        ware.add_cats(cats)
                    else:
                        print("Qoshilmadi")


start_project()
print("zor project ekan")