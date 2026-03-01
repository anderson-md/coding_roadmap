"""
Tests for Phase 1 — Functions Deep Dive
=========================================
These tests verify your understanding of:
- *args and **kwargs
- Closures
- Decorators
- Mutable default arguments
"""

import time
from io import StringIO
from unittest.mock import patch

import pytest

from phase1_foundations.examples.functions_deep_dive import (
    add_item_bad,
    add_item_good,
    demo_args_kwargs,
    make_multiplier,
    my_logger,
    my_timer,
)


class TestArgsKwargs:
    """Tests for *args and **kwargs understanding."""

    def test_demo_args_kwargs_with_args_only(self, capsys) -> None:
        """Test function handles positional arguments correctly."""
        demo_args_kwargs(1, 2, 3)
        captured = capsys.readouterr()
        assert "1" in captured.out
        assert "2" in captured.out
        assert "3" in captured.out

    def test_demo_args_kwargs_with_kwargs_only(self, capsys) -> None:
        """Test function handles keyword arguments correctly."""
        demo_args_kwargs(name="Matt", tool="Cline")
        captured = capsys.readouterr()
        assert "name" in captured.out or "Matt" in captured.out
        assert "tool" in captured.out or "Cline" in captured.out

    def test_demo_args_kwargs_with_both(self, capsys) -> None:
        """Test function handles mixed args and kwargs."""
        demo_args_kwargs(1, 2, 3, name="Matt", tool="Cline")
        captured = capsys.readouterr()
        # Should show both positional and keyword arguments
        assert captured.out  # Function should print something

    def test_demo_args_kwargs_with_no_arguments(self, capsys) -> None:
        """Test function handles no arguments gracefully."""
        demo_args_kwargs()
        # Should not crash


class TestClosures:
    """Tests for closure understanding."""

    def test_make_multiplier_doubles_value(self) -> None:
        """Test closure correctly multiplies by 2."""
        double = make_multiplier(2)
        assert double(5) == 10
        assert double(10) == 20
        assert double(0) == 0

    def test_make_multiplier_triples_value(self) -> None:
        """Test closure correctly multiplies by 3."""
        triple = make_multiplier(3)
        assert triple(5) == 15
        assert triple(10) == 30

    def test_make_multiplier_with_negative(self) -> None:
        """Test closure works with negative multiplier."""
        negate = make_multiplier(-1)
        assert negate(5) == -5
        assert negate(-3) == 3

    def test_make_multiplier_with_float(self) -> None:
        """Test closure works with float multiplier."""
        half = make_multiplier(0.5)
        assert half(10) == 5.0
        assert half(7) == 3.5

    def test_multiple_closures_are_independent(self) -> None:
        """Test that multiple closures maintain separate state."""
        double = make_multiplier(2)
        triple = make_multiplier(3)
        assert double(5) == 10
        assert triple(5) == 15


class TestDecorators:
    """Tests for decorator understanding."""

    def test_my_timer_measures_execution_time(self, capsys) -> None:
        """Test timer decorator prints execution time."""

        @my_timer
        def slow_function() -> None:
            time.sleep(0.1)

        slow_function()
        captured = capsys.readouterr()
        # Should print something about time/duration
        assert captured.out
        # Should contain a number (the time measurement)
        assert any(char.isdigit() for char in captured.out)

    def test_my_timer_returns_function_result(self) -> None:
        """Test timer decorator preserves function return value."""

        @my_timer
        def add(a: int, b: int) -> int:
            return a + b

        result = add(2, 3)
        assert result == 5

    def test_my_timer_with_no_delay(self, capsys) -> None:
        """Test timer works with instant functions."""

        @my_timer
        def fast_function() -> str:
            return "done"

        result = fast_function()
        assert result == "done"
        captured = capsys.readouterr()
        assert captured.out  # Should still print timing

    def test_my_logger_prints_before_and_after(self, capsys) -> None:
        """Test logger decorator prints before and after execution."""

        @my_logger
        def sample_function() -> None:
            print("executing")

        sample_function()
        captured = capsys.readouterr()
        # Should contain function name and status messages
        assert "sample_function" in captured.out or "Calling" in captured.out
        assert "Done" in captured.out or "done" in captured.out

    def test_my_logger_preserves_function_name(self) -> None:
        """Test logger uses functools.wraps to preserve function metadata."""

        @my_logger
        def my_function() -> None:
            """This is my function."""
            pass

        # If functools.wraps is used correctly, these should be preserved
        assert my_function.__name__ == "my_function"
        assert "This is my function" in (my_function.__doc__ or "")

    def test_my_logger_returns_function_result(self) -> None:
        """Test logger decorator preserves return value."""

        @my_logger
        def multiply(a: int, b: int) -> int:
            return a * b

        result = multiply(3, 4)
        assert result == 12

    def test_stacked_decorators(self, capsys) -> None:
        """Test both decorators can be stacked."""

        @my_timer
        @my_logger
        def decorated_function() -> str:
            return "success"

        result = decorated_function()
        assert result == "success"
        captured = capsys.readouterr()
        # Should have output from both decorators
        assert captured.out


class TestMutableDefaultArguments:
    """Tests for mutable default argument understanding."""

    def test_add_item_bad_demonstrates_the_problem(self) -> None:
        """Test that add_item_bad shows the mutable default trap."""
        # This test documents the problematic behavior
        result1 = add_item_bad("a")
        result2 = add_item_bad("b")
        # The problem: both calls share the same list!
        assert len(result2) == 2  # Should contain both "a" and "b"
        assert "a" in result2
        assert "b" in result2

    def test_add_item_good_with_none_default(self) -> None:
        """Test fixed version creates new list when none provided."""
        result1 = add_item_good("a")
        result2 = add_item_good("b")
        # Each call should get its own list
        assert result1 == ["a"]
        assert result2 == ["b"]
        assert result1 is not result2

    def test_add_item_good_with_provided_collection(self) -> None:
        """Test fixed version works with provided collection."""
        my_list = ["x", "y"]
        result = add_item_good("z", my_list)
        assert result == ["x", "y", "z"]
        assert result is my_list

    def test_add_item_good_multiple_calls_are_independent(self) -> None:
        """Test multiple calls with default argument are independent."""
        result1 = add_item_good("first")
        result2 = add_item_good("second")
        result3 = add_item_good("third")

        assert result1 == ["first"]
        assert result2 == ["second"]
        assert result3 == ["third"]

        # Verify they're different objects
        assert result1 is not result2
        assert result2 is not result3

    def test_add_item_good_preserves_existing_collection(self) -> None:
        """Test that provided collections are modified correctly."""
        existing = ["a", "b"]
        result = add_item_good("c", existing)
        assert existing == ["a", "b", "c"]
        assert result is existing
