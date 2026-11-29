# ==============================================================================
# Chapter 7: Tuples (`tuple`), Unpacking, Swapping, and Membership
# ==============================================================================
# Topic: Immutable ordered sequences, tuple unpacking, swapping, and `in`.
#
# Why we use / learn this:
#   Tuples group related items that should not change (e.g., fixed records,
#   coordinates, or multiple return values). They are slightly more memory-
#   efficient than lists and enable clean, Pythonic unpacking and swapping.
#
# How it works:
#   Tuples are created with parentheses `(...)` or comma-separated values.
#   Unpacking assigns each element to a matching variable by position. The `in`
#   operator tests whether an exact element exists inside the tuple.
# ==============================================================================

# Tuples

# Define an immutable tuple of three spice strings.
masala_spices = ("Cardamom", "Cloves", "Cinnamon")

# Tuple unpacking: assigns each element to a variable in one statement.
# The number of variables on the left must match the tuple length.
(spice1, spice2, spice3) = masala_spices

print(f"Main masala spices: {spice1}, {spice2}, {spice3}")

# Tuple packing & unpacking without parentheses: Python packs `2, 1` into a
# tuple on the right and unpacks it into `ginger_ratio` and `cardamom_ratio`.
ginger_ratio, cardamom_ratio = 2, 1
print(f"Ratio id G: {ginger_ratio}, and C: {cardamom_ratio}")

# Pythonic variable swap: the right side evaluates `(cardamom_ratio, ginger_ratio)`
# as a temporary tuple before unpacking, swapping values without a temp variable.
ginger_ratio, cardamom_ratio = cardamom_ratio, ginger_ratio
print(f"Ratio id G: {ginger_ratio}, and C: {cardamom_ratio}")

# Membership

# Case-Sensitive
# The `in` operator checks for exact equality against tuple elements.
# String comparisons are case-sensitive ("cinnamon" != "Cinnamon").
print(f"Is ginger in masala spices? {'Cinnamon' in masala_spices}")
