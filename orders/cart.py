from decimal import Decimal
class Cart:
    KEY = "cart"
    def __init__(self, request):
        self.session = request.session
        self.cart = self.session.get(self.KEY, {})
    def add(self, dish_id, price, qty=1):
        dish_id = str(dish_id)
        item = self.cart.get(dish_id, {"quantity":0,"price":str(price)})
        item["quantity"] += qty
        item["price"] = str(price)
        self.cart[dish_id] = item
        self.save()
    def remove(self, dish_id):
        self.cart.pop(str(dish_id), None); self.save()
    def clear(self):
        self.session[self.KEY] = {}; self.session.modified = True
    def __iter__(self):
        from menu.models import Dish
        dishes = Dish.objects.filter(id__in=self.cart.keys())
        for d in dishes:
            row = self.cart[str(d.id)]
            q = int(row["quantity"]); p = Decimal(row["price"])
            yield {"dish": d, "quantity": q, "price": p, "total": p*q}
    def total(self):
        from decimal import Decimal
        return sum(Decimal(r["price"])*int(r["quantity"]) for r in self.cart.values())
    def save(self):
        self.session[self.KEY] = self.cart; self.session.modified = True
