# PAROL="1234"
#
# class Category:
#     def __init__(self, id, title):
#         self.id = id
#         self.title = title
#         self.products = list()
#
#     def get_title(self):
#         return f" Nomi{self.title} ID {self.id}"
#
#     def add_product(self, product):
#         if isinstance(product, Product) and product.cat_id == self.id:
#             self.products.append(product)
#         else:
#             print("Xatolik yuz berdi ")
#
#     def get_products(self):
#         print(f"------------{self.title.upper()}----------")
#         data = [p.title for p in self.products]
#         return data
#         # for p in self.products:
#         #     print(p.title)
#
#
# cat = Category(1, 'oziq-ovqat')
# cat2 = Category(2, 'kiyim')
# cat3 = Category(3, 'texnika')
#
# jami=[cat,cat2,cat3]
# class Product:
#     def __init__(self, id, title, cat_id, price, quantity, ulchovi):
#         self.id = id
#         self.title = title
#         self.cat_id = cat_id
#         self.price = price
#         self.quantity = quantity
#         self.ulchovi = ulchovi
#
#     def get_info(self):
#         return f"""
#         ID={self.id} title:{self.title} narxi {self.price} miqdori {self.quantity} {self.ulchovi}
#
# """
#
#
# product = Product(1, 'olma', 1, 2, 15, 'kg')
# product4 = Product(4, 'nok', 1, 7, 30, 'kg')
# product2 = Product(2, 'kurtka', 2, 30, 8, 'dona')
# product3 = Product(3, 'tv', 3, 300, 15, 'dona')
#
# cat.add_product(product)
# cat.add_product(product4)
# # print(cat.get_products())
# cat2.add_product(product2)
# # print(cat2.get_products())
#
#
#
#
#
# class Warehouse:
#     def __init__(self,id,name):
#         self.id=id
#         self.name=name
#         self.cats=list()
#
#     def add_cats(self,cat_list):
#         for cat in cat_list:
#             if isinstance(cat,Category):
#                 self.cats.append(cat)
#             else:
#                 print("Biz bilan shartnomangiz yo'q")
#
#
#     def get_cats(self):
#         for c in self.cats:
#             print(c.get_products())
#
# #
# ware=Warehouse(1,"orikzor")
# # ware.add_cats(jami)
# # print(ware.get_cats())
#
# class User:
#     def __init__(self,id,username,balance):
#         self.id=id
#         self.username=username
#         self.balance=balance
#
#     def get_info(self):
#         return f"Korxona nomi:{self.username.upper()} BAlance {self.balance}"
#
# class Order:
#     def __init__(self,id,user_id,product_id):
#         self.id=id
#         self.user_id=user_id
#         self.product_id=product_id
#
#     def get_info(self):
#         return None
#
# cats=[]
# def start_project():
#     while True:
#         print("""
#         0 exit
#         1 register
#         2 for admin
#         3 view warehouse
#         4 order products
#
#         """)
#         user=int(input("Tanlang"))
#         if user==0:
#             break
#         if user==1:
#             id = int(input("idingizni yozing:"))
#             username = input(f"{id} kompaniyangizni yozing:")
#             balance = input(f"{username} balanceni yozing:")
#             user=User(id,username,balance)
#             print(f"{username.upper()} kompaniyasi royxatga olindi")
#             print(user.get_info())
#         elif user==2:
#             parol=input("Sirli parolni yoz:")
#             if parol==PAROL:
#                 print("""
#                 0 exit
#                 1 add cat
#                 2 add product
#                 3 add cat in warehouse
#
#                 """)
#                 admin=int(input("tanlang:"))
#                 if admin==0:
#                     break
#                 elif admin==1:
#                     id=int(input("id yozing"))
#                     title=input("title yozing")
#                     cat=Category(id,title)
#                     cats.append(cat)
#
#                 elif admin==2:
#                     for c in cats:
#                         print(c.get_title())
#                     id = int(input("id yozing"))
#                     title = input("title")
#                     cat_id = int(input("cat_id yozing"))
#                     price = int(input("price yozing"))
#                     quantity = int(input("miqdor"))
#                     ulchovi = input("olchovi")
#                     for i in cats:
#                         if cat_id==i.id:
#                             product=Product(id,title,cat_id,price,quantity,ulchovi)
#                             print(product.get_info())
#                 elif admin==3:
#                     admin_answer=input("Jamisini omborga qoshamizmi")
#                     if admin_answer=='ha':
#                         ware.add_cats(cats)
#                     else:
#                         print("Qoshilmadi")
#
#
# start_project()
#
#
#
#
#
#
