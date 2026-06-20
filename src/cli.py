"""
Command-line interface for file naming service.
"""

import argparse
import sys
from .generator import generate_filename


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Generate InGame Platform filename'
    )

    parser.add_argument('--hostname', '-H', required=True)
    parser.add_argument('--environment', '-E', required=True)
    parser.add_argument('--secret-key', '-S', required=True)
    parser.add_argument('--timestamp', '-T', type=int, required=True)

    args = parser.parse_args()

    try:
        filename = generate_filename(
            hostname=args.hostname,
            environment=args.environment,
            secret_key=args.secret_key,
            timestamp=args.timestamp
        )
        print(filename)
        return 0
    except (ValueError, TypeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
