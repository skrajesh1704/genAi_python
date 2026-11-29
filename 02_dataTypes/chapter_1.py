# ==============================================================================
# Chapter 1: Object Identity & Immutability (Integers)
# ==============================================================================
# Topic: How Python stores variables and why integers (`int`) are immutable.
#
# Why we use / learn this:
#   Understanding how variables reference objects in memory prevents subtle bugs
#   when reassigning values or passing data between functions.
#
# How it works:
#   In Python, variables are labels (references) pointing to objects in memory,
#   rather than fixed memory boxes. Immutable types like `int` cannot be altered
#   in place; reassigning a variable points that label to a brand-new object
#   with a different memory identity (`id()`).
# ==============================================================================

# Bind the name `sugar_amt` to an immutable integer object with value 2.
sugar_amt = 2
print(f"Initial sugar: {sugar_amt}")


# Reassigning `sugar_amt` does NOT modify the `2` object in memory.
# Instead, `sugar_amt` is rebound to point to a different `int` object (12).
sugar_amt = 12
print(f"Second Initial sugar: {sugar_amt}")

# `id()` returns the unique integer identity of an object (its memory address
# in CPython). Notice that 2 and 12 have different IDs, proving they are
# separate objects in memory.
print(f"ID of 2: {id(2)}")
print(f"ID of 12: {id(12)}")
