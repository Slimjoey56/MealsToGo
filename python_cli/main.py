"""Meals To Go: an interactive restaurant ordering app for the terminal.

Customers browse a menu, build a basket, remove items and check out. The basket
logic lives in :class:`Restaurant` and is completely separate from the
input/output functions, so it can be unit tested without simulating a keyboard.

Run with:
    python python_cli/main.py
"""

from dataclasses import dataclass
from decimal import Decimal

LINE_WIDTH = 43
CURRENCY = "GH₵"


@dataclass(frozen=True)
class MenuItem:
    """One dish on the menu. Frozen so menu entries can't be changed by accident."""

    name: str
    price: Decimal  # Decimal, not float, so totals never show rounding errors.
    category: str


MENU: dict[str, MenuItem] = {
    "1": MenuItem("Jollof Rice", Decimal("45.00"), "Main"),
    "2": MenuItem("Fried Rice", Decimal("48.00"), "Main"),
    "3": MenuItem("Waakye", Decimal("40.00"), "Main"),
    "4": MenuItem("Chicken Sandwich", Decimal("35.00"), "Quick Bites"),
    "5": MenuItem("Kelewele", Decimal("20.00"), "Sides"),
    "6": MenuItem("Fresh Sobolo", Decimal("12.00"), "Drinks"),
    "7": MenuItem("Mango Juice", Decimal("15.00"), "Drinks"),
}


class Restaurant:
    """Holds the menu and a single customer's basket.

    The basket maps menu numbers to quantities, e.g. ``{"1": 2}`` means two
    portions of Jollof Rice.
    """

    def __init__(self, name: str, menu: dict[str, MenuItem]):
        self.name = name
        self.menu = menu
        self.cart: dict[str, int] = {}

    def get_item(self, item_id: str) -> MenuItem | None:
        """Return the menu item for ``item_id``, or ``None`` if it doesn't exist."""
        return self.menu.get(item_id)

    def add_to_cart(self, item_id: str, quantity: int = 1) -> bool:
        """Add ``quantity`` of an item. Returns ``False`` for an unknown item or a quantity below 1."""
        if item_id not in self.menu or quantity < 1:
            return False
        self.cart[item_id] = self.cart.get(item_id, 0) + quantity
        return True

    def remove_from_cart(self, item_id: str) -> bool:
        """Remove an item (all of its quantity). Returns ``False`` if it wasn't in the basket."""
        return self.cart.pop(item_id, None) is not None

    def subtotal(self) -> Decimal:
        """Total price of everything in the basket."""
        return sum((self.menu[item_id].price * qty for item_id, qty in self.cart.items()), Decimal(0))

    def item_count(self) -> int:
        """Number of individual portions in the basket."""
        return sum(self.cart.values())

    def clear_cart(self) -> None:
        """Empty the basket, e.g. after checkout."""
        self.cart.clear()


# --- Terminal input and output ---------------------------------------------


def money(amount: Decimal | float) -> str:
    """Format an amount in Ghana cedis, e.g. ``GH₵12.00``."""
    return f"{CURRENCY}{Decimal(str(amount)):.2f}"


def show_menu(restaurant: Restaurant) -> None:
    """Print the menu as an aligned table."""
    print("\nTODAY'S MENU")
    print("-" * LINE_WIDTH)
    for item_id, item in restaurant.menu.items():
        print(f"{item_id}. {item.name:<22} {money(item.price):>10}  [{item.category}]")
    print("-" * LINE_WIDTH)


def show_cart(restaurant: Restaurant) -> None:
    """Print each basket line with its total, followed by the subtotal."""
    if not restaurant.cart:
        print("\nYour basket is empty. Add something delicious!")
        return

    print("\nYOUR BASKET")
    print("-" * LINE_WIDTH)
    for item_id, quantity in restaurant.cart.items():
        item = restaurant.menu[item_id]
        print(f"{item.name:<22} x{quantity:<3} {money(item.price * quantity):>10}")
    print("-" * LINE_WIDTH)
    print(f"Subtotal: {money(restaurant.subtotal())}")
    print(f"Items:    {restaurant.item_count()}")


def read_quantity(prompt: str = "Quantity: ") -> int:
    """Keep asking until the user enters a whole number greater than zero."""
    while True:
        raw_value = input(prompt).strip()
        if raw_value.isdigit() and int(raw_value) > 0:
            return int(raw_value)
        print("Enter a whole number greater than zero.")


def checkout(restaurant: Restaurant) -> None:
    """Show the final order, confirm it and empty the basket."""
    if not restaurant.cart:
        print("\nYour basket is empty. Add an item before checkout.")
        return

    show_cart(restaurant)
    print("\nORDER CONFIRMED!")
    print(f"Thank you for ordering from {restaurant.name}.")
    print(f"Your total is {money(restaurant.subtotal())}.")
    restaurant.clear_cart()


def add_item_flow(restaurant: Restaurant) -> None:
    """Ask for a menu number and quantity, then add the item to the basket."""
    show_menu(restaurant)
    item_id = input("\nEnter the item number: ").strip()

    # Validate the item before asking for a quantity, so a typo doesn't make the
    # user answer a second question for nothing.
    item = restaurant.get_item(item_id)
    if item is None:
        print("That menu number is not valid.")
        return

    quantity = read_quantity()
    restaurant.add_to_cart(item_id, quantity)
    print(f"Added {quantity} x {item.name} to your basket!")


def remove_item_flow(restaurant: Restaurant) -> None:
    """Show the basket and remove the item the user chooses."""
    show_cart(restaurant)
    if not restaurant.cart:
        return
    item_id = input("Enter the menu number to remove: ").strip()
    if restaurant.remove_from_cart(item_id):
        print("Item removed from your basket.")
    else:
        print("That item is not in your basket.")


MAIN_MENU = """
What would you like to do?
1. Browse menu
2. Add food to basket
3. View basket
4. Remove an item
5. Checkout
0. Exit"""


def run_app() -> None:
    """Main loop: show the options and dispatch the user's choice."""
    restaurant = Restaurant("Meals To Go", MENU)

    # Map each option to its handler. Adding a feature means adding one entry
    # here instead of growing an if/elif chain.
    actions = {
        "1": show_menu,
        "2": add_item_flow,
        "3": show_cart,
        "4": remove_item_flow,
        "5": checkout,
    }

    print("\n" + "=" * LINE_WIDTH)
    print("WELCOME TO MEALS TO GO".center(LINE_WIDTH))
    print("Good food. Good mood.".center(LINE_WIDTH))
    print("=" * LINE_WIDTH)

    while True:
        print(MAIN_MENU)
        choice = input("\nChoose an option: ").strip()

        if choice == "0":
            print("\nThanks for stopping by. Come hungry, leave happy!")
            break

        action = actions.get(choice)
        if action is None:
            print("Please choose one of the options shown.")
        else:
            action(restaurant)


if __name__ == "__main__":
    run_app()
