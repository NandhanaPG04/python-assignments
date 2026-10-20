class Product:
    def __init__(self, name, price, quantity):
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def apply_discount(self):
        return 0


class GroceryProduct(Product):
    def apply_discount(self):
        return self.get_price() * self.get_quantity() * 0.05


class ElectronicsProduct(Product):
    def apply_discount(self):
        return self.get_price() * self.get_quantity() * 0.10


class ClothingProduct(Product):
    def apply_discount(self):
        return self.get_price() * self.get_quantity() * 0.15


class BillingEngine:
    def __init__(self, products, loyalty):
        self.products = products
        self.loyalty = loyalty

    def generate_bill(self):
        total = 0
        category_discount = 0

        print("\n========== RETAIL STORE BILL ==========")

        for product in self.products:
            amount = product.get_price() * product.get_quantity()
            discount = product.apply_discount()
            final_amount = amount - discount

            print("\nProduct:", product.get_name())
            print("Price:", product.get_price())
            print("Quantity:", product.get_quantity())
            print("Amount:", round(amount, 2))
            print("Category Discount:", round(discount, 2))
            print("Final Amount:", round(final_amount, 2))

            total = total + final_amount
            category_discount = category_discount + discount

        if self.loyalty == "Regular":
            loyalty_discount = total * 0.02
        elif self.loyalty == "Silver":
            loyalty_discount = total * 0.05
        elif self.loyalty == "Gold":
            loyalty_discount = total * 0.10
        else:
            loyalty_discount = 0

        grand_total = total - loyalty_discount

        print("\n========== BILL SUMMARY ==========")
        print("Total Category Discount:", round(category_discount, 2))
        print("Amount After Category Discounts:", round(total, 2))
        print("Loyalty Tier:", self.loyalty)
        print("Loyalty Discount:", round(loyalty_discount, 2))
        print("Grand Total:", round(grand_total, 2))



p1 = GroceryProduct("Rice", 60, 5)
p2 = ElectronicsProduct("Headphones", 1500, 1)
p3 = ClothingProduct("Shirt", 800, 2)

products = [p1, p2, p3]


loyalty = input("Enter loyalty tier (Regular/Silver/Gold): ").capitalize()


bill = BillingEngine(products, loyalty)
bill.generate_bill()