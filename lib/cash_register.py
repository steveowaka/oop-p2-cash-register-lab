#!/usr/bin/env python3

class CashRegister:
  """A simple cash register that tracks items, a running total and discounts."""

  def __init__(self, discount=0):
        self.discount = discount        # percentage off, e.g. 20 means 20% off
        self.total = 0
        self.items = []
        self.previous_transactions = []

  @property
  def discount(self):
        return self._discount

  @discount.setter
  def discount(self, value):
        # Discount must be a whole number between 0 and 100
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

  def add_item(self, item, price, quantity=1):
        """Add an item (quantity times) and increase the total."""
        amount = price * quantity
        self.total += amount
        self.items.extend([item] * quantity)
        # Remember this transaction so it can be voided later
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity, "amount": amount}
        )

  def apply_discount(self):
        """Take the discount percentage off the total."""
        if self.discount == 0:
            print("There is no discount to apply.")
            return
        self.total -= self.total * self.discount / 100
        # Shows whole numbers without a trailing
        total = int(self.total) if float(self.total).is_integer() else self.total
        print(f"After the discount, the total comes to ${total}.")

  def void_last_transaction(self):
        """Undo the most recent add_item call."""
        if not self.previous_transactions:
            print("There are no transactions to void.")
            return
        last = self.previous_transactions.pop()
        self.total -= last["amount"]
        # Removes the voided items from the end of the items list
        for _ in range(last["quantity"]):
            self.items.pop()
        
        self.total = round(self.total, 2)
