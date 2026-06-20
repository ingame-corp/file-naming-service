# File Naming Service

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Secure file naming generator for InGame Platform infrastructure components.

## Installation

```bash
pip install file-naming-service
```

## Quick Start

```python
from file_naming_service import generate_filename

filename = generate_filename(
    hostname="your-server-hostname",
    environment="your-environment",
    secret_key="your-secret-key",
    timestamp=1234567890
)

print(filename)
# Output: logo_1234567890_a1b2c3d4.jpg
```

## Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [API Reference](docs/API_REFERENCE.md)

## License

MIT License - see [LICENSE](LICENSE) for details.
