from dataclasses import dataclass, field
from urllib.parse import urlparse


@dataclass
class BrowserPolicy:
    enabled: bool = False
    allow_private: bool = False
    allowed_domains: list[str] = field(default_factory=list)
    max_bytes: int = 2_000_000
    timeout_seconds: float = 20.0
    headless_enabled: bool = False

    def check(self, url: str) -> None:
        if not self.enabled:
            raise PermissionError("browser reader is disabled by configuration")
        host = (urlparse(url).hostname or "").lower()
        if not host:
            raise ValueError("missing host")
        if self.allowed_domains and not any(
            host == d or host.endswith("." + d) for d in self.allowed_domains
        ):
            raise PermissionError(f"domain {host} is not allow-listed")
