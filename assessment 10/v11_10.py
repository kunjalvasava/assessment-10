class Shop:
    def __init__(self):
        self.products = []
    def add_product(self,product):
        self.products.append(product) 

    def list_product(self):
        print("Products: ",self.products)     

shop = Shop()
shop.add_product("Pen")
shop.add_product("Book")   
shop.list_product()       