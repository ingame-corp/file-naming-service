# API Reference

## generate_filename()

```python
def generate_filename(
    hostname: str,
    environment: str,
    secret_key: str,
    timestamp: int
) -> str
```

### Parameters

- `hostname` (str): Server hostname, e.g., `"your-server-hostname"`
- `environment` (str): Environment name, e.g., `"your-environment"`
- `secret_key` (str): Server secret key, e.g., `"your-secret-key"`
- `timestamp` (int): Unix timestamp, e.g., `1234567890`

### Returns

Generated filename: `"logo_<timestamp>_<suffix>.jpg"`

### Example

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
