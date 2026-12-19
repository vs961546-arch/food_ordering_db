"""Database configuration for the Food Ordering and Delivery System.

Credentials come from ENVIRONMENT VARIABLES ONLY - no password is
stored in this file, and nothing here is ever sent to the frontend.

Required:
    DB_PASSWORD   MySQL password for DB_USER
Optional (defaults below):
    DB_HOST, DB_PORT, DB_USER, DB_NAME
"""

import os
from pathlib import Path


def load_local_env():
    """Load simple KEY=VALUE settings from backend/.env without extra packages."""
    env_file = Path(__file__).with_name(".env")
    if not env_file.exists():
        return

    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        key, separator, value = line.partition("=")
        if not separator:
            continue

        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("\"", "'"):
            value = value[1:-1]
        os.environ.setdefault(key, value)


load_local_env()

DB_HOST = os.environ.get("DB_HOST" )
DB_PORT = int(os.environ.get("DB_PORT" ))
DB_USER = os.environ.get("DB_USER"  )
DB_PASSWORD = os.environ.get("DB_PASSWORD")
DB_NAME = os.environ.get("DB_NAME" )
import os
DB_SSL_CA="-----BEGIN CERTIFICATE-----
MIIERDCCAqygAwIBAgIUAkwCu29uGRhEYV7LENmXbCZyIV0wDQYJKoZIhvcNAQEM
BQAwOjE4MDYGA1UEAwwvYzRmZmVlOGItZjVlZi00MzQ5LTkxYjctYTdjNDViZmE5
MDU5IFByb2plY3QgQ0EwHhcNMjYxMjE4MTkxMzEzWhcNMzYxMjE1MTkxMzEzWjA6
MTgwNgYDVQQDDC9jNGZmZWU4Yi1mNWVmLTQzNDktOTFiNy1hN2M0NWJmYTkwNTkg
UHJvamVjdCBDQTCCAaIwDQYJKoZIhvcNAQEBBQADggGPADCCAYoCggGBALaK5sHy
qbUuP5c1FAHAE96cEZLHKzGRh+TEziXTuBTtaWD+NVBtKFE/y+DaWllXLjR02sjh
daqDiod4xg8iAgE8aqS0aicYQHeEI1dA0Yi95hhVEG6XSYN5APiFw3vGgHewrQN6
JXiKc7RKAWq+zCu4EUXHKXt8KG1yo7c9ck/oJvZ8XeEJMhKqUk9ClvwC2Ry0DmFf
15rs4nBC2BQeWlonUDr5NzjA+f6VDWQqf8tGsaCDl/qB6UdL54Cs2x9P836FqR7R
gkvcLDMxBLx5GN4Hi8z3ZeJJFsKiPZTYqxVzkMv34rVkloOS/BPseDWK4CMGsuIN
oNOydLDBkUvSDCJvnyGrY+dsqpTna549LN60vm3hCEaBiTf8nIp6Wq8JoIO8RRpq
TjvgrBskbrT1eIf79PgMdJqgCS3Cf0XLqatVaMGfcn9ugB2jOF5UgBVZ9cieYttb
g9rpY8H387vENOtuh4oKASsIFPEvWqKg4rB+GdU0zQHmM2g2u8jFu3/WhQIDAQAB
o0IwQDAdBgNVHQ4EFgQU+K+yY0wBweS43RjItEQqBvB4bpMwEgYDVR0TAQH/BAgw
BgEB/wIBADALBgNVHQ8EBAMCAQYwDQYJKoZIhvcNAQEMBQADggGBAFOqLTGM2cYU
DC99RwfFeSgK9zXeatCPteXDs66fd18S2JxWiS7wLS9BF7vkQEjvZLL4AVnlgmyr
FzvN6Nr8rWfjTt0Xgza2W0nRb3ez/FiC5q01p9/+0ioEPnysMsFPxUtTS+c6JVTb
n93NjV6iRPH/QFVyTEf3F0edYvg+qk6+m/Sycvh1xcv8vUglq+iEcNZYtjdT61r2
gr6mBWh6lp5y46vzcgssjtP9gL629GJOHQhHc4wf+2J2DvnXRNyUX1wrDV6Bkp+N
zCBEH8zQ/u192AarZyh2+AU+46tcWX0hPmVFJJ+h8+Aovf4B44wgm2N+2r8cRPtx
y7AI9Pcofm5ylTnFvYX8gw/F5mxl6L/FGAsna4W7YLS4cpIYC9CGJxwSbXd2dQMG
1ESG0DzsmTYmQTXzJiQSFSkTikNIKrIAGP1AX9rp0HNvOCF2yDL53DeL3ngqiVdi
UHP47HBCmO9HJAKghFjrRj3RYOGyBXuY0pghHvrfuSHpyg7wUy6dnA==
-----END CERTIFICATE-----
"
# DB_SSL_CA = os.getenv("DB_SSL_CA")
