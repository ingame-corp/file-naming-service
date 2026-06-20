"""
Basic usage example for file naming service.
"""

from file_naming_service import generate_filename


def main():
    filename = generate_filename(
        hostname="your-server-hostname",
        environment="your-environment",
        secret_key="your-secret-key",
        timestamp=1234567890
    )

    print(f"Generated filename: {filename}")


if __name__ == '__main__':
    main()
