# ==============================================================================
# Chapter 11: Specialized Data Types (`namedtuple` & `arrow`)
# ==============================================================================
# Topic: Structured immutable records with `collections.namedtuple` and
#        human-friendly timezone-aware datetimes with the `arrow` library.
#
# Why we use / learn this:
#   Beyond built-in types, Python's standard library (`collections`) and
#   third-party packages (`arrow`) provide expressive types for structured
#   records and timezone conversions without boilerplate classes.
#
# How it works:
#   `arrow.utcnow()` captures the current UTC time, and `.to(tz)` returns a
#   converted `Arrow` datetime object. `namedtuple(name, fields)` dynamically
#   generates an immutable tuple subclass whose elements can be accessed by name.
# ==============================================================================

from collections import namedtuple
import arrow

# Capture the current UTC timestamp as an `Arrow` object.
brewing_time = arrow.utcnow()
# `.to("Europe/Rome")` returns a new `Arrow` instance converted to Rome local time.
# (Note: `.to()` is non-mutating, so assign its result if you need to use it later.)
brewing_time.to("Europe/Rome")


# `namedtuple` defines a lightweight, immutable tuple subclass named `chaiProfile`
# with named attributes `flavour` and `aroma` (e.g., `chaiProfile("Spicy", "Rich")`).
chaiProfile = namedtuple("chaiProfile", ["flavour", "aroma"])
