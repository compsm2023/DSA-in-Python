"""
Unit tests for Stack.is_empty method in stack3.py

Covers:
- Happy paths: empty stack, non-empty stack
- Edge cases: multiple push/pop, repeated is_empty calls, stack after all pops

Markers:
- @pytest.mark.happy_path
- @pytest.mark.edge_case
"""

import pytest
from stack3 import Stack

@pytest.mark.usefixtures("stack_instance")
class TestStackIsEmpty:
    @pytest.fixture(autouse=True)
    def stack_instance(self):
        """Fixture to provide a fresh Stack instance for each test."""
        self.stack = Stack()

    # -------------------- Happy Path Tests --------------------

    @pytest.mark.happy_path
    def test_new_stack_is_empty(self):
        """Test that a newly created stack is empty."""
        assert self.stack.is_empty() is True

    @pytest.mark.happy_path
    def test_stack_not_empty_after_push(self):
        """Test that stack is not empty after pushing an element."""
        self.stack.push(42)
        assert self.stack.is_empty() is False

    @pytest.mark.happy_path
    def test_stack_empty_after_push_and_pop(self):
        """Test that stack is empty after pushing and popping a single element."""
        self.stack.push(99)
        self.stack.pop()
        assert self.stack.is_empty() is True

    @pytest.mark.happy_path
    def test_stack_not_empty_with_multiple_elements(self):
        """Test that stack is not empty after pushing multiple elements."""
        for i in range(5):
            self.stack.push(i)
        assert self.stack.is_empty() is False

    # -------------------- Edge Case Tests --------------------

    @pytest.mark.edge_case
    def test_stack_empty_after_multiple_push_and_pop(self):
        """Test that stack is empty after pushing and popping multiple elements."""
        for i in range(10):
            self.stack.push(i)
        for _ in range(10):
            self.stack.pop()
        assert self.stack.is_empty() is True

    @pytest.mark.edge_case
    def test_stack_is_empty_called_multiple_times(self):
        """Test that calling is_empty repeatedly does not affect stack state."""
        assert self.stack.is_empty() is True
        assert self.stack.is_empty() is True
        self.stack.push(1)
        assert self.stack.is_empty() is False
        assert self.stack.is_empty() is False

    @pytest.mark.edge_case
    def test_stack_empty_after_pop_all_elements(self):
        """Test that stack is empty after popping all elements one by one."""
        elements = [1, 2, 3, 4, 5]
        for el in elements:
            self.stack.push(el)
        for _ in elements:
            self.stack.pop()
        assert self.stack.is_empty() is True

    @pytest.mark.edge_case
    def test_stack_empty_after_alternate_push_pop(self):
        """Test stack is_empty after alternating push and pop operations."""
        self.stack.push(1)
        self.stack.pop()
        assert self.stack.is_empty() is True
        self.stack.push(2)
        assert self.stack.is_empty() is False
        self.stack.pop()
        assert self.stack.is_empty() is True

    @pytest.mark.edge_case
    def test_stack_empty_after_pop_on_empty(self):
        """Test that is_empty remains True after popping from an empty stack (should handle gracefully)."""
        # If pop on empty raises, this will fail, but is_empty should remain True
        try:
            self.stack.pop()
        except Exception:
            pass
        assert self.stack.is_empty() is True