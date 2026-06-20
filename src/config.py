"""
Configuration management for file naming service.
"""

import os
from typing import Dict, Optional


def get_config() -> Dict[str, Optional[str]]:
    """
    Get configuration from environment variables.

    Returns:
        Dictionary with configuration values
    """
    return {
        'hostname': os.getenv('FILENS_HOSTNAME', 'localhost'),
        'environment': os.getenv('FILENS_ENVIRONMENT', 'development'),
        'secret_key': os.getenv('FILENS_SECRET_KEY'),
    }
