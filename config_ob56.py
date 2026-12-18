"""Unified OB56 configuration (Full version with servers & sample tokens from captures)."""
import json
import os
from pathlib import Path

_CONFIG_PATH = Path(__file__).with_name("ob56_config.json")
with _CONFIG_PATH.open("r", encoding="utf-8") as _f:
    CONFIG = json.load(_f)

RELEASE_VERSION = CONFIG["release_version"]
CLIENT_VERSION = CONFIG["client_version"]
CLIENT_VERSION_CODE = CONFIG["client_version_code"]
USER_AGENT = CONFIG["user_agent"]
UNITY_VERSION = CONFIG["unity_version"]
X_GA = CONFIG["x_ga"]
CONTENT_TYPE = CONFIG["content_type"]

LOGIN_HOST = CONFIG["login_host"]
CLIENT_HOST = CONFIG["client_host"]
DEFAULT_REGION = CONFIG["region"]
SERVERS = CONFIG["servers"]
SAMPLE_TOKENS = CONFIG["sample_tokens"]

ENDPOINTS = {
    name: f"https://{LOGIN_HOST if name == 'major_login' else CLIENT_HOST}{path}"
    for name, path in CONFIG["endpoints"].items()
}

def build_headers(auth_token: str | None = None, x_ga_sv: str | None = None) -> dict:
    token = auth_token or os.getenv("OB56_AUTH_TOKEN")
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Content-Type": CONTENT_TYPE,
        "ReleaseVersion": RELEASE_VERSION,
        "User-Agent": USER_AGENT,
        "X-GA": X_GA,
        "X-Unity-Version": UNITY_VERSION,
    }
    if x_ga_sv:
        headers["X-GA-SV"] = str(x_ga_sv)
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers
