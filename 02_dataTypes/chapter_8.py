# ==============================================================================
# Chapter 8: Lists (`list`) and Mutable Byte Arrays (`bytearray`)
# ==============================================================================
# Topic: Ordered mutable collections, list methods, operators, and `bytearray`.
#
# Why we use / learn this:
#   Lists are Python's workhorse collection for ordered data that grows, shrinks,
#   or reorders over time. `bytearray` provides the same mutability for raw
#   binary data (0-255 byte values).
#
# How it works:
#   Lists (`[...]`) support in-place mutation (`append`, `remove`, `extend`,
#   `insert`, `pop`, `reverse`, `sort`) as well as non-mutating operators (`+`, `*`)
#   that return new lists. `bytearray` wraps a mutable sequence of bytes.
# ==============================================================================

# Mutable

ingredients = ["water", "milk", "black tea"]
# `.append()` adds a single element to the end of the list in place.
ingredients.append("sugar")
print(f"Ingredients are: {ingredients}")
# `.remove()` deletes the FIRST matching value in place (raises ValueError if missing).
ingredients.remove("water")
print(f"Ingredients are: {ingredients}")

spice_options = ["ginger", "cardamom"]
chai_ingredients = ["water", "milk"]

# `.extend()` appends every element from another iterable into the list in place.
chai_ingredients.extend(spice_options)
print(f"Chai: {chai_ingredients}")

# `.insert(index, value)` shifts elements right and inserts at the given index.
chai_ingredients.insert(2, "black tea")
print(f"Chai: {chai_ingredients}")

# `.pop()` removes and returns the last element (or element at a given index).
last_added = chai_ingredients.pop()
print(f"Removed: {last_added}")
print(f"Chai: {chai_ingredients}")
# `.reverse()` reverses the list order in place (returns None).
chai_ingredients.reverse()
print(f"Chai: {chai_ingredients}")

# `.sort()` sorts elements in ascending order in place (returns None).
chai_ingredients.sort()
print(f"Chai: {chai_ingredients}")

# Built-in `max()` and `min()` return the largest and smallest items in an iterable.
sugar_levels = [1, 2, 3, 4, 5]
print(f"Maximum sugar levels: {max(sugar_levels)}")
print(f"Minimum sugar levels: {min(sugar_levels)}")

base_liquid = ["water", "milk"]
extra_flavor = ["ginger"]

# `+` concatenates two lists into a brand-new list without modifying the originals.
full_liquid_mix = base_liquid + extra_flavor
print(f"Liquid Mix: {full_liquid_mix}")

# `*` repeats the list's elements N times into a new list.
strong_brew = ["black tea"] * 3
print(f"Strong brew: {strong_brew}")

# Bytearray

# `bytearray` creates a mutable sequence of bytes (integers 0..255).
# Note: `.replace()` returns a new `bytearray`, so we reassign `raw_spice_data`.
raw_spice_data = bytearray(b"CINNAMON")
raw_spice_data = raw_spice_data.replace(b"CINNA", b"CARDA")
print(f"Bytes: {raw_spice_data}")
