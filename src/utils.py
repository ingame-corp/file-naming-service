"""
Utility functions for validation.
"""

import re
from typing import List

VALID_ENVIRONMENTS = {'development', 'staging', 'production'}


def validate_hostname(hostname: str) -> bool:
    """Validate hostname format."""
    if not isinstance(hostname, str):
        return False
    if len(hostname) == 0 or len(hostname) > 64:
        return False
    if hostname.startswith('-') or hostname.endswith('-'):
        return False
    pattern = r'^[a-zA-Z0-9-]+$'
    return bool(re.match(pattern, hostname))


def validate_environment(environment: str) -> bool:
    """Validate environment name."""
    return environment in VALID_ENVIRONMENTS
