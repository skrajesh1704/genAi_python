# ==============================================================================
# Chapter 5: Floating-Point Numbers (`float`) and Precision
# ==============================================================================
# Topic: Real-number representation, precision limits, and `sys.float_info`.
#
# Why we use / learn this:
#   Floats represent continuous quantities (temperatures, weights, ratios),
#   but binary hardware cannot represent every base-10 fraction exactly.
#   Knowing float precision limits prevents bugs in equality checks and math.
#
# How it works:
#   Python `float` uses IEEE 754 double-precision (64-bit) binary floating-point
#   arithmetic. The `sys.float_info` struct exposes the exact limits (max, min,
#   epsilon, significant digits) on the current platform.
# ==============================================================================

# Real Numbers
import sys

ideal_temp = 95.5
current_temp = 95.499998885566

print(f"Ideal Temp: {ideal_temp}")
print(f"Current Temp: {current_temp}")
# Subtracting two close floats can reveal tiny binary representation artifacts
# (e.g., extra trailing digits beyond the 15-17 significant decimal digits).
print(f"Difference Temp: {ideal_temp - current_temp}")

# `sys.float_info` prints a named tuple of platform float characteristics,
# including `max`, `min`, `dig` (decimal digits of precision), and `epsilon`.
print(sys.float_info)
