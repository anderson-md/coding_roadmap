"""
Phase 1 — Classes Deep Dive
============================
Fill in each section from memory. Focus on the 'why', not just the syntax.
"""

from dataclasses import dataclass


# ── 1. Dunder methods ─────────────────────────────────────────────────────────

class Engineer:
    """
    TODO: Build this class from scratch.
    - __init__: takes first_name, last_name, discipline (e.g. "Automation")
    - __repr__: machine-readable representation (used in debugger/REPL)
    - __str__: human-readable representation (used in print())
    - __eq__: two Engineers are equal if they have the same first+last name
    """
    pass


# ── 2. @classmethod and @staticmethod ────────────────────────────────────────

class AutomationConfig:
    """
    TODO: Add:
    - A @classmethod 'from_dict' that creates an instance from a dictionary
    - A @staticmethod 'validate_node_name' that checks if a string is a valid node name
      (no spaces, alphanumeric + underscores only)
    Explain in comments: why classmethod vs staticmethod?
    """
    def __init__(self, node_name: str, plc_address: str, enabled: bool = True):
        self.node_name = node_name
        self.plc_address = plc_address
        self.enabled = enabled


# ── 3. Inheritance and super() ────────────────────────────────────────────────

class Device:
    """Base class for plant devices."""
    def __init__(self, tag: str, description: str):
        self.tag = tag
        self.description = description

    def status(self) -> str:
        return f"{self.tag}: OK"


class Valve(Device):
    """
    TODO: Subclass Device.
    - Add a `position` attribute (0–100, percent open)
    - Override status() to include position info
    - Use super().__init__() correctly
    """
    pass


class ControlValve(Valve):
    """
    TODO: Subclass Valve.
    - Add a `setpoint` attribute
    - Override status() to show position vs setpoint
    - Use super() through the full chain
    """
    pass


# ── 4. @property ──────────────────────────────────────────────────────────────

class Instrument:
    """
    TODO: Add a @property called `eu_value` that converts a raw 0-100 signal
    to engineering units using low_eu and high_eu range.
    Add a setter that validates the raw value is 0-100.

    Example:
        pt = Instrument("PT-101", low_eu=0.0, high_eu=150.0)
        pt.raw = 50
        pt.eu_value  # → 75.0
    """
    def __init__(self, tag: str, low_eu: float, high_eu: float):
        self.tag = tag
        self.low_eu = low_eu
        self.high_eu = high_eu
        self._raw = 0.0

    @property
    def raw(self):
        return self._raw

    # TODO: Add @raw.setter with validation
    # TODO: Add @property eu_value


# ── Run / test ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Engineer ===")
    # e1 = Engineer("Matt", "Smith", "Automation")
    # e2 = Engineer("Matt", "Smith", "Controls")
    # print(repr(e1))
    # print(str(e1))
    # print(e1 == e2)

    print("\n=== Valve chain ===")
    # v = ControlValve("FV-201", "Feed Valve", position=45, setpoint=50)
    # print(v.status())

    print("\n=== Instrument property ===")
    # pt = Instrument("PT-101", low_eu=0.0, high_eu=150.0)
    # pt.raw = 50
    # print(pt.eu_value)  # expect 75.0
