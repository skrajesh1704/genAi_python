# ==============================================================================
# Chapter 2: Mutability in Action (Sets)
# ==============================================================================
# Topic: Mutable objects and in-place modification using Python `set`.
#
# Why we use / learn this:
#   Mutable collections let us add, remove, or update items efficiently without
#   allocating a brand-new container on every change. Knowing which types are
#   mutable helps you avoid unintended side effects when sharing references.
#
# How it works:
#   Unlike `int` or `str`, a `set` is mutable. Calling methods like `.add()`
#   modifies the existing object directly in memory, so its `id()` remains the
#   same before and after modification.
# ==============================================================================

# Create an empty set using `set()`. (Note: `{}` creates an empty dict, not a set.)
spice_mix = set()
# Record the object's unique memory identity before we mutate it.
print(f"Initial spice mix id: {id(spice_mix)}")

# `.add()` inserts elements into the existing `set` object in place.
# Sets store unique, unordered, hashable items—duplicates are ignored.
spice_mix.add('Ginger')
spice_mix.add('Cardamom')
# Print the updated set contents (its underlying `id(spice_mix)` is unchanged).
print(f"After spice mix id: {spice_mix}")
