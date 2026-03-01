"""
Tests for Phase 1 — Classes Deep Dive
======================================
These tests verify your understanding of:
- Dunder methods (__init__, __repr__, __str__, __eq__)
- @classmethod and @staticmethod
- Inheritance and super()
- @property decorators
"""

import re

import pytest

from phase1_foundations.examples.classes_deep_dive import (
    AutomationConfig,
    ControlValve,
    Device,
    Engineer,
    Instrument,
    Valve,
)


class TestEngineerDunderMethods:
    """Tests for Engineer class dunder methods."""

    def test_engineer_init(self) -> None:
        """Test Engineer initializes with correct attributes."""
        eng = Engineer("Matt", "Smith", "Automation")
        assert eng.first_name == "Matt"
        assert eng.last_name == "Smith"
        assert eng.discipline == "Automation"

    def test_engineer_repr(self) -> None:
        """Test __repr__ returns machine-readable representation."""
        eng = Engineer("Matt", "Smith", "Automation")
        repr_str = repr(eng)
        # Should be machine-readable, typically shows how to recreate object
        assert "Engineer" in repr_str
        assert "Matt" in repr_str
        assert "Smith" in repr_str

    def test_engineer_str(self) -> None:
        """Test __str__ returns human-readable representation."""
        eng = Engineer("Matt", "Smith", "Automation")
        str_repr = str(eng)
        # Should be human-readable
        assert "Matt" in str_repr
        assert "Smith" in str_repr
        # str() is typically more friendly than repr()
        assert isinstance(str_repr, str)

    def test_engineer_equality_same_name(self) -> None:
        """Test two Engineers with same name are equal."""
        eng1 = Engineer("Matt", "Smith", "Automation")
        eng2 = Engineer("Matt", "Smith", "Controls")
        # Same first+last name = equal, even with different discipline
        assert eng1 == eng2

    def test_engineer_equality_different_name(self) -> None:
        """Test two Engineers with different names are not equal."""
        eng1 = Engineer("Matt", "Smith", "Automation")
        eng2 = Engineer("John", "Doe", "Automation")
        assert eng1 != eng2

    def test_engineer_equality_different_last_name(self) -> None:
        """Test Engineers with different last names are not equal."""
        eng1 = Engineer("Matt", "Smith", "Automation")
        eng2 = Engineer("Matt", "Jones", "Automation")
        assert eng1 != eng2


class TestAutomationConfigClassStaticMethods:
    """Tests for @classmethod and @staticmethod understanding."""

    def test_automation_config_init(self) -> None:
        """Test basic initialization works."""
        config = AutomationConfig("Node_01", "192.168.1.10")
        assert config.node_name == "Node_01"
        assert config.plc_address == "192.168.1.10"
        assert config.enabled is True

    def test_automation_config_init_with_disabled(self) -> None:
        """Test initialization with enabled=False."""
        config = AutomationConfig("Node_02", "192.168.1.11", enabled=False)
        assert config.enabled is False

    def test_from_dict_classmethod(self) -> None:
        """Test @classmethod from_dict creates instance from dictionary."""
        data = {
            "node_name": "Node_03",
            "plc_address": "192.168.1.12",
            "enabled": True
        }
        config = AutomationConfig.from_dict(data)
        assert isinstance(config, AutomationConfig)
        assert config.node_name == "Node_03"
        assert config.plc_address == "192.168.1.12"
        assert config.enabled is True

    def test_from_dict_with_minimal_data(self) -> None:
        """Test from_dict works with minimal required fields."""
        data = {
            "node_name": "Node_04",
            "plc_address": "192.168.1.13"
        }
        config = AutomationConfig.from_dict(data)
        assert config.enabled is True  # Should use default

    def test_validate_node_name_staticmethod_valid(self) -> None:
        """Test @staticmethod validates correct node names."""
        assert AutomationConfig.validate_node_name("Node_01") is True
        assert AutomationConfig.validate_node_name("PLC_Master") is True
        assert AutomationConfig.validate_node_name("Node123") is True
        assert AutomationConfig.validate_node_name("ABC_123_XYZ") is True

    def test_validate_node_name_staticmethod_invalid_spaces(self) -> None:
        """Test staticmethod rejects node names with spaces."""
        assert AutomationConfig.validate_node_name("Node 01") is False
        assert AutomationConfig.validate_node_name("PLC Master") is False

    def test_validate_node_name_staticmethod_invalid_chars(self) -> None:
        """Test staticmethod rejects node names with special chars."""
        assert AutomationConfig.validate_node_name("Node-01") is False
        assert AutomationConfig.validate_node_name("Node.01") is False
        assert AutomationConfig.validate_node_name("Node@01") is False
        assert AutomationConfig.validate_node_name("Node#01") is False

    def test_validate_node_name_can_call_without_instance(self) -> None:
        """Test staticmethod can be called without creating an instance."""
        # This is the key difference from regular methods
        result = AutomationConfig.validate_node_name("Test_Node")
        assert result is True


class TestInheritanceAndSuper:
    """Tests for inheritance and super() usage."""

    def test_device_base_class(self) -> None:
        """Test Device base class works correctly."""
        device = Device("PMP-101", "Primary Pump")
        assert device.tag == "PMP-101"
        assert device.description == "Primary Pump"
        assert device.status() == "PMP-101: OK"

    def test_valve_inherits_from_device(self) -> None:
        """Test Valve properly inherits from Device."""
        valve = Valve("FV-201", "Feed Valve", position=75)
        assert isinstance(valve, Device)
        assert valve.tag == "FV-201"
        assert valve.description == "Feed Valve"
        assert valve.position == 75

    def test_valve_overrides_status(self) -> None:
        """Test Valve overrides status() to include position."""
        valve = Valve("FV-201", "Feed Valve", position=75)
        status = valve.status()
        assert "FV-201" in status
        assert "75" in status or "75%" in status
        # Should show position info
        assert status != "FV-201: OK"  # Should be different from base

    def test_valve_position_range(self) -> None:
        """Test Valve handles different position values."""
        valve_closed = Valve("FV-202", "Valve", position=0)
        valve_half = Valve("FV-203", "Valve", position=50)
        valve_open = Valve("FV-204", "Valve", position=100)

        assert valve_closed.position == 0
        assert valve_half.position == 50
        assert valve_open.position == 100

    def test_control_valve_inherits_from_valve(self) -> None:
        """Test ControlValve properly inherits from Valve."""
        cv = ControlValve("FV-301", "Control Valve", position=45, setpoint=50)
        assert isinstance(cv, Valve)
        assert isinstance(cv, Device)
        assert cv.tag == "FV-301"
        assert cv.description == "Control Valve"
        assert cv.position == 45
        assert cv.setpoint == 50

    def test_control_valve_overrides_status(self) -> None:
        """Test ControlValve overrides status() to show position vs setpoint."""
        cv = ControlValve("FV-301", "Control Valve", position=45, setpoint=50)
        status = cv.status()
        assert "FV-301" in status
        assert "45" in status
        assert "50" in status
        # Should show both position and setpoint

    def test_control_valve_status_at_setpoint(self) -> None:
        """Test ControlValve status when position matches setpoint."""
        cv = ControlValve("FV-302", "Control Valve", position=50, setpoint=50)
        status = cv.status()
        assert "50" in status

    def test_inheritance_chain_three_levels(self) -> None:
        """Test three-level inheritance chain works correctly."""
        cv = ControlValve("FV-303", "Test", position=25, setpoint=30)
        # Should have all attributes from full chain
        assert hasattr(cv, "tag")  # From Device
        assert hasattr(cv, "description")  # From Device
        assert hasattr(cv, "position")  # From Valve
        assert hasattr(cv, "setpoint")  # From ControlValve


class TestPropertyDecorators:
    """Tests for @property understanding."""

    def test_instrument_init(self) -> None:
        """Test Instrument initializes correctly."""
        pt = Instrument("PT-101", low_eu=0.0, high_eu=150.0)
        assert pt.tag == "PT-101"
        assert pt.low_eu == 0.0
        assert pt.high_eu == 150.0

    def test_instrument_raw_property_getter(self) -> None:
        """Test raw property can be read."""
        pt = Instrument("PT-101", low_eu=0.0, high_eu=150.0)
        assert pt.raw == 0.0  # Default value

    def test_instrument_raw_property_setter(self) -> None:
        """Test raw property can be set."""
        pt = Instrument("PT-101", low_eu=0.0, high_eu=150.0)
        pt.raw = 50
        assert pt.raw == 50

    def test_instrument_raw_setter_validates_range(self) -> None:
        """Test raw setter validates 0-100 range."""
        pt = Instrument("PT-101", low_eu=0.0, high_eu=150.0)

        # Valid values should work
        pt.raw = 0
        assert pt.raw == 0
        pt.raw = 100
        assert pt.raw == 100
        pt.raw = 50
        assert pt.raw == 50

        # Invalid values should raise error
        with pytest.raises((ValueError, AssertionError)):
            pt.raw = -10

        with pytest.raises((ValueError, AssertionError)):
            pt.raw = 101

    def test_instrument_eu_value_property(self) -> None:
        """Test eu_value property converts raw to engineering units."""
        pt = Instrument("PT-101", low_eu=0.0, high_eu=150.0)
        pt.raw = 50
        # 50% of 0-150 range = 75.0
        assert pt.eu_value == 75.0

    def test_instrument_eu_value_at_zero(self) -> None:
        """Test eu_value at 0% raw."""
        pt = Instrument("PT-102", low_eu=0.0, high_eu=150.0)
        pt.raw = 0
        assert pt.eu_value == 0.0

    def test_instrument_eu_value_at_full_scale(self) -> None:
        """Test eu_value at 100% raw."""
        pt = Instrument("PT-103", low_eu=0.0, high_eu=150.0)
        pt.raw = 100
        assert pt.eu_value == 150.0

    def test_instrument_eu_value_with_offset_range(self) -> None:
        """Test eu_value with non-zero low_eu."""
        # Temperature sensor: 0% = -50°C, 100% = 150°C
        tt = Instrument("TT-201", low_eu=-50.0, high_eu=150.0)
        tt.raw = 0
        assert tt.eu_value == -50.0

        tt.raw = 50
        assert tt.eu_value == 50.0  # Midpoint: (-50 + 150) / 2

        tt.raw = 100
        assert tt.eu_value == 150.0

    def test_instrument_eu_value_calculation_accuracy(self) -> None:
        """Test eu_value calculation is accurate across range."""
        pt = Instrument("PT-104", low_eu=0.0, high_eu=100.0)

        test_cases = [
            (0, 0.0),
            (25, 25.0),
            (50, 50.0),
            (75, 75.0),
            (100, 100.0),
        ]

        for raw_val, expected_eu in test_cases:
            pt.raw = raw_val
            assert pt.eu_value == pytest.approx(expected_eu)
