# ==============================================================================
# Chapter 9: Sets (`set`) and Mathematical Set Operations
# ==============================================================================
# Topic: Unordered unique collections, set algebra (`|`, `&`, `-`), and frozensets.
#
# Why we use / learn this:
#   Sets automatically deduplicate items and provide fast O(1) average-time
#   membership checks, plus clean mathematical operations for comparing groups
#   (finding common items, combining groups, or finding differences).
#
# How it works:
#   Sets (`{...}`) use hash tables internally, so elements must be hashable
#   and order is not guaranteed. Operators `|`, `&`, and `-` compute union,
#   intersection, and difference, each returning a new `set`.
# ==============================================================================

# Sets

essential_spices = {"Cardamom", "Ginger", "Cinnamon"}
optional_spices = {"Cloves", "Ginger", "Black Pepper"}

# Union (`|`): all unique elements present in either set.
all_spices = essential_spices | optional_spices
print(f"All Spices: {all_spices}")

# Intersection (`&`): only elements present in BOTH sets.
common_spices = essential_spices & optional_spices
print(f"Common Spices: {common_spices}")

# Difference (`-`): elements in `essential_spices` that are NOT in `optional_spices`.
only_essential_spices = essential_spices - optional_spices
print(f"Only Essential Spices: {only_essential_spices}")

# Membership (`in`): O(1) average-time hash lookup.
print(f"Is 'Cloves' in optional spices? {'Cloves' in optional_spices}")


# FrozenSets
# Note: `frozenset([...])` is the immutable, hashable counterpart to `set`.
# Because it cannot be modified after creation, a `frozenset` can be used as
# a dictionary key or stored inside another `set`.
