import re
from urllib.parse import urlparse

BLOCKED_SCHEMES = {'javascript', 'data', 'vbscript', 'file'}

VANITY_RE = re.compile(r'^[a-zA-Z0-9_-]{3,50}$')

def validate_url(url: str) -> tuple[bool, str]:
    if not url:
        return False, "URL is required."

    if len(url) > 2048:
        return False, "URL is not valid."
        
    if not re.match(r'^[a-zA-Z][a-zA-Z0-9+\-.]*://', url):
        url = 'https://' + url

    try:
        parsed = urlparse(url)
    except Exception:
        return False, "URL is not valid."

    if parsed.scheme not in ('http', 'https'):
        return False, f"URL is not valid."

    host = parsed.hostname
    if not host:
        return False, "URL is not valid."

    if host in BLOCKED_SCHEMES:
        return False, "URL is not valid."

    if host != 'localhost' and '.' not in host:
        return False, "URL is not valid."

    private_ip_re = re.compile(
        r'^(127\.|10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.|169\.254\.|0\.0\.0\.0|::1$)'
    )
    if private_ip_re.match(host):
        return False, "URL is not valid."

    return True, url


def validate_vanity(vanity: str) -> tuple[bool, str]:
    if not VANITY_RE.match(vanity):
        return False, (
            "Vanity must be 3 to 50 characters and contain only "
            "letters, digits, hyphens, or underscores."
        )
    return True, ''
