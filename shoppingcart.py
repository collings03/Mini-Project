
def add_item(item, cart=[]):
    cart.append(item)
    return cart


print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", cart=["bread"]))
print(add_item("eggs"))


def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []

    cart.append(item)
    return cart


print("\nFixed Version:")
print(add_item_fixed("apple"))
print(add_item_fixed("banana"))


def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):
    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty
    })


def update_price(price_tuple, new_price):
    # Tuples are immutable.
    # The following line raises TypeError.
    price_tuple[0] = new_price


def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount_amount = total * (cart["discount"] / 100)

    return total - discount_amount


cart1 = create_cart("Aarav", 10)
cart2 = create_cart("Meera", 5)

add_to_cart(cart1, "Laptop", 50000, 1)
add_to_cart(cart1, "Mouse", 1000, 2)

add_to_cart(cart2, "Keyboard", 2000, 1)
add_to_cart(cart2, "Monitor", 15000, 1)

print("\nCart 1")
print(cart1)

print("\nCart 2")
print(cart2)

print("\nCart 1 Total:", calculate_total(cart1))
print("Cart 2 Total:", calculate_total(cart2))

price_data = (500,)

try:
    update_price(price_data, 700)
except TypeError as e:
    print("\nTuple Error:", e)
