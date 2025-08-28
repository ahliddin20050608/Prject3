class Shop:
    
    def __init__(self, mahsulotlar):
        self.mahsulotlar = mahsulotlar

    def add_product(self, product):
         
        if product not in self.mahsulotlar:
            self.mahsulotlar.append(product)
            print(f"{product} mahsuloti qo'shildi.")
            print(f"Bizning mahsulotlar ro`yxati: {self.mahsulotlar}")
        else:
            print("Bu mahsulot bizda bor ekan")
        
    def remove_product(self, product):
        if product in self.mahsulotlar:
            self.mahsulotlar.remove(product)
            print(f"{product} mahsuloti o`chirib tashlandi.\nBizda qolgan mahsulotlar; {self.mahsulotlar}")
        else:
            print("Bizda bunday mahsulot yoq")

    def find_by_name(self, product):
        if product in self.mahsulotlar:
            print(product)
        else:
            print("Bizda bunday mahsulot yoq.")
pr1 = Shop(["qaychi", "qogoz", "kley", "gul"])

pr1.add_product("noutbuk")
pr1.remove_product("qaychi")
pr1.find_by_name("qaychi")