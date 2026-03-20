"""
Example: Demonstrating the two-layer binding architecture for Apothesis.

Layer 1 (_apothesis_core.Site) — raw C++ bindings via pybind11.
Layer 2 (apothesis.Site)       — Pythonic wrapper with properties and __repr__.
"""

import sys
import os

# Ensure Python can find _apothesis_core (in build/) and apothesis/ (in .)
_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_dir, "build"))
sys.path.insert(0, _dir)

# --- Layer 1: Raw C++ bindings ----------------------------------------------
print("=" * 60)
print("Layer 1: Raw pybind11 bindings (_apothesis_core.Site)")
print("=" * 60)

from _apothesis_core import Site as RawSite

raw = RawSite()
raw.setID(42)
raw.setHeight(10)
raw.setLabel("CO*")
raw.setOccupied(True)

print(f"  getID()       = {raw.getID()}")
print(f"  getHeight()   = {raw.getHeight()}")
print(f"  getLabel()    = {raw.getLabel()}")
print(f"  isOccupied()  = {raw.isOccupied()}")

raw.increaseHeight(3)
print(f"  After increaseHeight(3): getHeight() = {raw.getHeight()}")

raw.decreaseHeight(1)
print(f"  After decreaseHeight(1): getHeight() = {raw.getHeight()}")


# --- Layer 2: Pythonic API ---------------------------------------------------
print()
print("=" * 60)
print("Layer 2: Pythonic wrapper (apothesis.Site)")
print("=" * 60)

from apothesis import Site

s = Site(id=7, height=5, label="O*")
print(f"  repr:      {s}")
print(f"  s.id       = {s.id}")
print(f"  s.height   = {s.height}")
print(f"  s.label    = {s.label}")
print(f"  s.occupied = {s.occupied}")

s.occupied = True
s.increase_height(2)
print(f"  After s.occupied = True, s.increase_height(2):")
print(f"  repr:      {s}")

# Demonstrate property setters
s.label = "CO2*"
s.height = 20
print(f"  After s.label = 'CO2*', s.height = 20:")
print(f"  repr:      {s}")

# Equality based on id
s2 = Site(id=7, height=99, label="X")
print(f"\n  s == s2 (same id=7): {s == s2}")
print(f"  hash(s) == hash(s2): {hash(s) == hash(s2)}")
