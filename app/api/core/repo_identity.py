import hashlib
import re


def make_repo_key(repo_url: str, branch: str = "main") -> str:
    normalized = f"{repo_url.strip()}@{branch.strip() or 'main'}"
    digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:12]
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", normalized).strip("-").lower()[:40]
    return f"{slug}-{digest}" if slug else digest
