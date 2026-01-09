
class Category:
    def __init__(self, id, title):
        self.id = id
        self.title = title
        self.products = list()

    def get_title(self):
        return f" Nomi{self.title} ID {self.id}"

    def add_product(self, product):
        if isinstance(product, Product) and product.cat_id == self.id:
            self.products.append(product)
        else:
            print("Xatolik yuz berdi ")

    def get_products(self):
        print(f"------------{self.title.upper()}----------")
        data = [p.title for p in self.products]
        return data
        # for p in self.products:
        #     print(p.title)
