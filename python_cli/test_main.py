"""Unit tests for the basket logic and formatting in ``main.py``."""

import io
import unittest
from decimal import Decimal
from unittest.mock import patch

from main import MENU, Restaurant, add_item_flow, money, read_quantity


class RestaurantTests(unittest.TestCase):
    def setUp(self):
        self.restaurant = Restaurant("Test Kitchen", MENU)

    def test_add_item_and_calculate_subtotal(self):
        self.assertTrue(self.restaurant.add_to_cart("1", 2))
        self.assertEqual(self.restaurant.subtotal(), Decimal("90.00"))
        self.assertEqual(self.restaurant.item_count(), 2)

    def test_adding_same_item_twice_accumulates_quantity(self):
        self.restaurant.add_to_cart("6")
        self.restaurant.add_to_cart("6", 3)
        self.assertEqual(self.restaurant.cart, {"6": 4})

    def test_invalid_item_is_not_added(self):
        self.assertFalse(self.restaurant.add_to_cart("99"))
        self.assertEqual(self.restaurant.cart, {})

    def test_zero_quantity_is_rejected(self):
        self.assertFalse(self.restaurant.add_to_cart("1", 0))

    def test_remove_item(self):
        self.restaurant.add_to_cart("2")
        self.assertTrue(self.restaurant.remove_from_cart("2"))
        self.assertFalse(self.restaurant.remove_from_cart("2"))
        self.assertEqual(self.restaurant.subtotal(), 0)

    def test_clear_cart(self):
        self.restaurant.add_to_cart("3", 2)
        self.restaurant.clear_cart()
        self.assertEqual(self.restaurant.cart, {})
        self.assertEqual(self.restaurant.item_count(), 0)


class FormattingAndInputTests(unittest.TestCase):
    def test_money_format(self):
        self.assertEqual(money(12), "GH₵12.00")
        self.assertEqual(money(Decimal("7.5")), "GH₵7.50")

    @patch("builtins.input", side_effect=["abc", "0", "-2", "3"])
    def test_read_quantity_retries_until_valid(self, _mock_input):
        with patch("sys.stdout", new_callable=io.StringIO):
            self.assertEqual(read_quantity(), 3)

    @patch("builtins.input", side_effect=["42"])
    def test_invalid_menu_number_does_not_ask_for_quantity(self, mock_input):
        restaurant = Restaurant("Test Kitchen", MENU)
        with patch("sys.stdout", new_callable=io.StringIO):
            add_item_flow(restaurant)
        self.assertEqual(mock_input.call_count, 1)
        self.assertEqual(restaurant.cart, {})


if __name__ == "__main__":
    unittest.main()
