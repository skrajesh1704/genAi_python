# ==============================================================================
# Chapter 3: Integers (`int`) and Arithmetic Operators
# ==============================================================================
# Topic: Whole numbers, arithmetic operations, division modes, and readability.
#
# Why we use / learn this:
#   Integers are fundamental for counting, indexing, and discrete math. Python
#   supports arbitrary-precision integers (limited only by available memory) and
#   provides distinct operators for exact vs. whole-number division.
#
# How it works:
#   Standard operators (`+`, `-`, `*`, `**`) perform exact integer arithmetic,
#   while `/` always returns a `float` (true division) and `//` performs floor
#   division (rounding down to the nearest whole number).
# ==============================================================================

# Integer

black_tea_grams = 14
ginger_grams = 3

# Addition (`+`) and subtraction (`-`) with two `int` operands produce an `int`.
total_grams = black_tea_grams + ginger_grams

print(f"Total grams of base tea is {total_grams}")

remaining_tea = black_tea_grams - ginger_grams
print(f"Total grams of remaining tea is {remaining_tea}")

# True division (`/`) ALWAYS returns a floating-point number (`float`),
# even if the division is exact (e.g., 8 / 4 -> 2.0).
milk_liters = 7
serving = 4
milk_per_serving = milk_liters/serving
print(f"Milk per serving is {milk_per_serving}")

# Floor division (`//`) divides and rounds down toward negative infinity,
# returning an `int` when both operands are `int` (7 // 4 -> 1).
total_tea_bags = 7
pots = 4
bags_per_pot = total_tea_bags // pots
print(f"While tea bags per pot: {bags_per_pot}")

# True division (`/`) here yields a repeating decimal float (10 / 3 -> 3.3333...).
# (For the integer remainder, Python also offers the modulo operator `%`.)
total_cardamom_pods = 10
pods_per_cup = 3
leftover_pods = total_cardamom_pods / pods_per_cup
print(f"Leftover C pods {leftover_pods}")


# Exponentiation (`**`) raises the left operand to the power of the right (2^3 = 8).
base_flavor_strength = 2
scale_factor = 3
powerful_flavor = base_flavor_strength ** scale_factor
print(f"Scaled flavor strength {powerful_flavor}")

# Underscores (`_`) can be placed inside numeric literals as visual separators
# (like commas in prose) to make large numbers easier to read; Python ignores them.
total_tea_leaves_harvested = 1_000_000_000
print(f"Tea leaves : {total_tea_leaves_harvested}")
