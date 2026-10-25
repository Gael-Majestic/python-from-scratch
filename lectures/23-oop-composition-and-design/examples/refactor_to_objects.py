# Lecture 23 - refactoring procedural code into objects, keeping the same results.
# Run:  python lectures/23-oop-composition-and-design/examples/refactor_to_objects.py

VAT_RATE = 0.15

# ---------------------------------------------------------------- before: dicts and loose functions
products = {"kettle": 499.0, "mug": 89.5, "coffee": 159.0}
cart = []  # list of [name, quantity]; anyone can put anything in it


def add_to_cart(name, quantity):
    for line in cart:
        if line[0] == name:
            line[1] += quantity
            return
    cart.append([name, quantity])


def cart_total():
    subtotal = sum(products[name] * quantity for name, quantity in cart)
    return round(subtotal * (1 + VAT_RATE), 2)


add_to_cart("kettle", 1)
add_to_cart("mug", 2)
add_to_cart("mug", 2)
procedural_total = cart_total()
print(f"procedural version: cart {cart}, total R{procedural_total:,.2f}")


# ---------------------------------------------------------------- after: objects with responsibilities
class Product:
    def __init__(self, name, price):
        if price < 0:
            raise ValueError("price cannot be negative")
        self.name = name
        self.price = price


class LineItem:
    """One product and how many of it: knows its own subtotal."""

    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity


class Cart:
    """Owns its line items; the only way to change them is through its methods."""

    def __init__(self, vat_rate=VAT_RATE):
        self._items = {}  # product name -> LineItem
        self.vat_rate = vat_rate

    def add(self, product, quantity=1):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if product.name in self._items:
            self._items[product.name].quantity += quantity
        else:
            self._items[product.name] = LineItem(product, quantity)

    def total(self):
        subtotal = sum(item.subtotal() for item in self._items.values())  # delegation to each line
        return round(subtotal * (1 + self.vat_rate), 2)

    def summary(self):
        return [(item.product.name, item.quantity) for item in self._items.values()]


catalogue = {name: Product(name, price) for name, price in products.items()}
shopping = Cart()
shopping.add(catalogue["kettle"])
shopping.add(catalogue["mug"], 2)
shopping.add(catalogue["mug"], 2)
print(f"object version:     cart {shopping.summary()}, total R{shopping.total():,.2f}")

print("\nWhat the object version adds:")
try:
    shopping.add(catalogue["coffee"], -3)
except ValueError as error:
    print(f"  shopping.add(coffee, -3) -> ValueError: {error}")
cart.append(["coffee", -3])  # the procedural cart accepts anything
print(f"  the procedural cart happily accepts ['coffee', -3]: total now R{cart_total():,.2f}")
export_cart = Cart(vat_rate=0)  # a second, independent cart with different settings: easy
export_cart.add(catalogue["coffee"], 2)
print(f"  a second cart without VAT: R{export_cart.total():,.2f} (no globals to juggle)")

assert procedural_total == shopping.total() == round((499.0 + 4 * 89.5) * 1.15, 2)
assert export_cart.total() == 318.0
