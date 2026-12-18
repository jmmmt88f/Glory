"""OB56 offline project validator. It never contacts game servers."""
from pathlib import Path
import json, re
from config_ob56 import CONFIG, ENDPOINTS
from clan_client import get_request_join_clan_request, get_quit_clan_request

ROOT = Path(__file__).resolve().parent

def main():
    print("=" * 54)
    print("OB56 - MERGED OFFLINE PROJECT CHECK")
    print("=" * 54)
    print(f"Release: {CONFIG['release_version']}")
    print(f"Client: {CONFIG['client_version']} ({CONFIG['client_version_code']})")
    print(f"Region: {CONFIG['region']}")
    print("Endpoints:")
    for key, value in ENDPOINTS.items(): print(f"  {key}: {value}")
    for name, fn in (("RequestJoinClan", get_request_join_clan_request), ("QuitClan", get_quit_clan_request)):
        req=fn(); print(f"{name} captured payload: {len(req['data'])} bytes (preview only)")
    reqdir=ROOT/"captures"/"requests"
    for p in sorted(reqdir.glob("*.txt")):
        text=p.read_text(encoding="utf-8",errors="replace")
        print(f"Capture: {p.name} - {len(text)} chars - {'token redacted' if '[REDACTED' in text else 'no bearer value'}")
    print("\nPASS: configuration and local capture files loaded.")
    print("OFFLINE ONLY: no authentication, network requests, or clan changes were performed.")

if __name__ == "__main__": main()
