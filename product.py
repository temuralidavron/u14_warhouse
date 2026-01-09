class Product:
    def __init__(self, id, title, cat_id, price, quantity, ulchovi):
        self.id = id
        self.title = title
        self.cat_id = cat_id
        self.price = price
        self.quantity = quantity
        self.ulchovi = ulchovi

    def get_info(self):
        return f"""
        ID={self.id} title:{self.title} narxi {self.price} miqdori {self.quantity} {self.ulchovi}

"""


ism='valijon'