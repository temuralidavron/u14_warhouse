class Warehouse:
    def __init__(self,id,name):
        self.id=id
        self.name=name
        self.cats=list()

    def add_cats(self,cat_list):
        for cat in cat_list:
            if isinstance(cat,Category):
                self.cats.append(cat)
            else:
                print("Biz bilan shartnomangiz yo'q")


    def get_cats(self):
        for c in self.cats:
            print(c.get_products())

#
ware=Warehouse(1,"orikzor")
