import re

SECRET_PATTERNS = [
    re.compile(r'(?i)(api[_-]?key|apikey)\s*[:=]\s*["\']?[a-zA-Z0-9_\-]{16,}'),
    re.compile(r'(?i)(secret|token|password|passwd|pwd)\s*[:=]\s*["\']?[a-zA-Z0-9_\-!@#$%^&*]{8,}'),
    re.compile(r'(?i)sk-[a-zA-Z0-9\-]{20,}'),
    re.compile(r'(?i)pk-[a-zA-Z0-9\-]{20,}'),
    re.compile(r'-----BEGIN\s+(RSA\s+)?PRIVATE\s+KEY-----'),
    re.compile(r'(?i)(ghp_|gho_|ghu_|ghs_|ghr_)[a-zA-Z0-9]{36,}'),
    re.compile(r'(?i)(AKIA[0-9A-Z]{16})'),
    re.compile(r'(?i)(eyJ[a-zA-Z0-9\-_]{10,}\.[a-zA-Z0-9\-_]{10,}\.[a-zA-Z0-9\-_]{10,})'),
]


def contains_secret(text: str) -> tuple[bool, str]:
    for pattern in SECRET_PATTERNS:
        match = pattern.search(text)
        if match:
            return True, f"Possible secret detected matching pattern: {match.group()[:30]}..."
    return False, ""
