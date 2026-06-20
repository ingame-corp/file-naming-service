"""
File Naming Service

Secure file naming generator for InGame Platform.
"""

__version__ = "1.2.0"
__author__ = "InGame Corp"
__license__ = "MIT"

from .generator import generate_filename

__all__ = ['generate_filename']
