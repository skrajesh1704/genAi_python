# ==============================================================================
# Chapter 4: Booleans (`bool`), Truthiness, and Logical Operators
# ==============================================================================
# Topic: Boolean values (`True`/`False`), numeric upcasting, `bool()`, and logic.
#
# Why we use / learn this:
#   Booleans drive all conditional branching and decision-making in programs.
#   Understanding truthiness and `bool` as a subtype of `int` clarifies how
#   Python evaluates conditions and expressions.
#
# How it works:
#   In Python, `bool` is a subclass of `int` where `True == 1` and `False == 0`.
#   Any object can also be tested for truthiness via `bool(x)`: zero, `None`,
#   and empty collections are `False`; almost everything else is `True`.
# ==============================================================================

# Boolean

is_boiling = True
stir_count = 5
# Because `bool` subclasses `int`, `True` is implicitly upcast to `1` in
# arithmetic (`5 + True == 6`), while `False` behaves as `0`.
total_actions = stir_count + is_boiling  # upcasting
print(f"Total actions: {total_actions}")

# `bool()` converts any value to `True` or `False` using truthiness rules:
# `0`, `0.0`, `""`, `[]`, `{}`, `set()`, and `None` are all falsy (`False`).
milk_present = 0  # no milk
print(f"Is there milk? {bool(milk_present)}")

# Logical Section (and, or, not)

water_hot = True
tea_added = False

# Logical `and` returns `True` only if BOTH operands are truthy.
# It short-circuits: if the left operand is falsy, the right side isn't evaluated.
can_serve = water_hot and tea_added
print(f"Can serve chai? {can_serve}")
