# ==============================================================================
# Chapter 10: Dictionaries (`dict`) — Key-Value Mappings
# ==============================================================================
# Topic: Creating, reading, updating, and deleting key-value pairs in a `dict`.
#
# Why we use / learn this:
#   Dictionaries map unique keys to values with fast O(1) average-time lookups,
#   making them ideal for structured records, configurations, and JSON-like data.
#
# How it works:
#   Dictionaries are mutable and preserve insertion order (Python 3.7+).
#   Keys must be hashable (e.g., `str`, `int`, `tuple`), while values can be any
#   Python object.
# ==============================================================================

# Dictionary

# Create a dictionary using the `dict()` constructor with keyword arguments.
chai_order = dict(type="Masala Chai", size="Large", sugar=2)
print(f"Chai Order: {chai_order}")

# Create an empty dictionary with `{}` and assign keys dynamically.
chai_recipe = {}
chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"
print(f"Recipe Base: {chai_recipe['base']}")
print(f"Recipe: {chai_recipe}")
# `del` removes a key-value pair by key (raises KeyError if the key is absent).
del chai_recipe["liquid"]
print(f"Recipe: {chai_recipe}")

# `in` checks whether a KEY exists in the dictionary (not values).
print(f"Is sugar in the order? {'sugar' in chai_order}")

# Rebind `chai_order` to a new dictionary.
chai_order = dict(type="Ginger Chai", size="Medium", sugar=1)

# Dictionary view methods return dynamic views of keys, values, or (key, value) tuples:
# print(f"Order details (keys): {chai_order.keys()}")
# print(f"Order details (values): {chai_order.values()}")
# print(f"Order details (items): {chai_order.items()}")

# `.popitem()` removes and returns the last inserted `(key, value)` pair (LIFO).
last_item = chai_order.popitem()
print(f"Removed last item: {last_item}")

# `.update()` merges another dict into `chai_recipe` in place, overwriting
# any matching keys and adding new ones.
extra_spices = {"cardamom": "crushed", "ginger": "sliced"}
chai_recipe.update(extra_spices)

print(f"Updated chai recipe: {chai_recipe}")

# `.get(key, default)` safely looks up a key and returns `default` if missing,
# avoiding a `KeyError` crash.
customer_note = chai_order.get("size", "No Note")
print(f"Customer Note is: {customer_note}")
