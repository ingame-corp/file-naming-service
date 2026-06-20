"""
Filename generator using hash-based algorithm.
"""

import hashlib
from typing import Union


def generate_filename(
    hostname: str,
    environment: str,
    secret_key: str,
    timestamp: Union[int, str]
) -> str:
    """
    Generate secure filename using hash-based algorithm.

    Args:
        hostname: Server hostname (e.g., 'your-server-hostname')
        environment: Environment name (e.g., 'your-environment')
        secret_key: Server secret key
        timestamp: Unix timestamp

    Returns:
        Generated filename (e.g., 'logo_1234567890_a1b2c3d4.jpg')

    Example:
        >>> generate_filename(
        ...     hostname="your-server-hostname",
        ...     environment="your-environment",
        ...     secret_key="your-secret-key",
        ...     timestamp=1234567890
        ... )
        'logo_1234567890_a1b2c3d4.jpg'
    """
    if not isinstance(hostname, str) or not hostname:
        raise ValueError("hostname must be a non-empty string")

    if not isinstance(environment, str) or not environment:
        raise ValueError("environment must be a non-empty string")

    if not isinstance(secret_key, str) or not secret_key:
        raise ValueError("secret_key must be a non-empty string")

    try:
        timestamp_int = int(timestamp)
    except (ValueError, TypeError):
        raise TypeError("timestamp must be an integer or numeric string")

    if timestamp_int < 0:
        raise ValueError("timestamp must be non-negative")

    data = f"{timestamp_int}{hostname}{environment}{secret_key}"
    hash_obj = hashlib.sha256(data.encode())
    hash_hex = hash_obj.hexdigest()
    suffix = hash_hex[:8]

    filename = f"logo_{timestamp_int}_{suffix}.jpg"
    return filename
