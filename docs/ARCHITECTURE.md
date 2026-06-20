# File Naming Algorithm Architecture

## Algorithm Specification

### Input Parameters

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| `hostname` | string | Server hostname (max 64 chars) | `your-server-hostname` |
| `environment` | string | Deployment environment | `your-environment` |
| `secret_key` | string | Server-side secret key | `your-secret-key` |
| `timestamp` | integer | Unix timestamp | `1234567890` |

### Generation Process

```
Input: timestamp, hostname, environment, secret_key
         ↓
Concatenation: timestamp + hostname + environment + secret_key
         ↓
SHA256 Hash
         ↓
Extract first 8 characters as suffix
         ↓
Generate: logo_<timestamp>_<suffix>.jpg
```

### Example

```python
# Input
timestamp = 1234567890
hostname = "your-server-hostname"
environment = "your-environment"
secret_key = "your-secret-key"

# Process
data = "1234567890your-server-hostnameyour-environmentyour-secret-key"
hash = SHA256(data.encode())
suffix = hash[:8]  # "a1b2c3d4"

# Result
filename = "logo_1234567890_a1b2c3d4.jpg"
```
