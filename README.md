# Meals To Go

**A terminal food-ordering app in pure Python: browse a Ghanaian menu, build a basket and check out. Structured with classes and covered by unit tests.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![No dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Tests](https://img.shields.io/badge/tests-unittest-brightgreen)

## Features

- Menu of seven items in Ghana cedis: Jollof Rice, Fried Rice, Waakye, Chicken Sandwich, Kelewele, Sobolo and Mango Juice
- Add items in any quantity, view the basket with a running subtotal, remove items and check out
- Input validation: an invalid menu choice or quantity shows a message instead of crashing the app

## Run it

```bash
git clone https://github.com/Slimjoey56/MealsToGo.git
cd MealsToGo
python python_cli/main.py
```

No third-party packages needed. Run the tests with:

```bash
python -m unittest discover -s python_cli -p "test_*.py" -v
```

## Design

| Component | Responsibility |
|---|---|
| `MenuItem` (frozen dataclass) | One menu entry: name, `Decimal` price and category |
| `Restaurant` | Holds the menu and basket: `add_to_cart`, `remove_from_cart`, `subtotal`, `item_count`, `clear_cart` |
| `show_menu`, `show_cart`, `checkout`, `read_quantity` | Terminal display and input handling |
| `run_app` | Main loop, which uses a dispatch table to map options to handler functions |

Separating the business logic (`Restaurant`) from input and output means the basket logic can be tested without simulating keyboard input. See [`python_cli/README.md`](python_cli/README.md) for more detail.

## Repository layout

```text
MealsToGo/
├── python_cli/        # the ordering app and its tests
└── App.js, app.json   # Expo (React Native) starter for a planned mobile version
```

The Expo files are an unmodified starter template, kept for a planned mobile version of the app.

## Note

The Python app was built with AI assistance as a guided learning project.

## Author

**Jehosaphat Brobbey Impiani**
[GitHub](https://github.com/Slimjoey56) · [LinkedIn](https://www.linkedin.com/in/jehosaphat-brobbey-impiani-9797b8252/)
