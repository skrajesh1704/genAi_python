# ==============================================================================
# Chapter 6: Strings (`str`), Slicing, and UTF-8 Encoding
# ==============================================================================
# Topic: Immutable text sequences, f-strings, slicing, and byte encoding/decoding.
#
# Why we use / learn this:
#   Strings are the primary type for human-readable text. Slicing lets us
#   extract substrings cleanly, while `.encode()` / `.decode()` bridge Unicode
#   text (`str`) and raw binary data (`bytes`) for files, APIs, and networks.
#
# How it works:
#   A `str` is an immutable sequence of Unicode code points indexed from 0.
#   Slicing uses `[start:stop:step]` (with `stop` exclusive). `.encode("utf-8")`
#   serializes Unicode characters into UTF-8 `bytes`, and `.decode("utf-8")`
#   reconstructs the original `str`.
# ==============================================================================

chai_type = "Ginger chai"
customer_name = "Princess"

# f-strings (`f"..."`) evaluate expressions inside `{}` and format them into text.
print(f"Order for {customer_name} : {chai_type} please !")

# String slicing syntax: `text[start:stop:step]`
# - `start` is inclusive (defaults to 0)
# - `stop` is exclusive (defaults to end of string)
# - `step` is the stride (negative step traverses in reverse)
chai_desc = "Aromatic and Bold"
print(f"First word: {chai_desc[0:8]}")   # Characters at indices 0..7 -> "Aromatic"
print(f"Last word: {chai_desc[12:]}")    # From index 12 to the end -> " Bold"
print(f"Short hand: {chai_desc[::-1]}")  # Step -1 reverses the entire string

# Non-ASCII characters (like 'é' in "Spécial") require multi-byte encoding in UTF-8.
label_text = "Chai Spécial"
# `.encode("utf-8")` converts the `str` into an immutable `bytes` object (`b'...'`).
encoded_label = label_text.encode("utf-8")
print(f"Non encoded text: {label_text}")
print(f"Encoded label: {encoded_label}")

# `.decode("utf-8")` converts the UTF-8 `bytes` object back into a Unicode `str`.
decoded_label = encoded_label.decode("utf-8")
print(f"Decoded label: {decoded_label}")
