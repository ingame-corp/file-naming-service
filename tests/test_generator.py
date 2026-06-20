"""
Unit tests for filename generator.
"""

import pytest
from file_naming_service import generate_filename


class TestGenerateFilename:
    """Test suite for generate_filename function."""

    def test_basic_generation(self):
        """Test basic filename generation."""
        result = generate_filename(
            hostname="your-server-hostname",
            environment="your-environment",
            secret_key="test-key-1234",
            timestamp=1234567890
        )

        assert result.startswith("logo_1234567890_")
        assert result.endswith(".jpg")

    def test_deterministic(self):
        """Test that same inputs produce same output."""
        inputs = {
            'hostname': 'your-server-hostname',
            'environment': 'your-environment',
            'secret_key': 'test-key-1234',
            'timestamp': 1234567890
        }

        result1 = generate_filename(**inputs)
        result2 = generate_filename(**inputs)

        assert result1 == result2
