"""OB56 Clan endpoint helper using raw hex payloads and sample token from config."""
from config_ob56 import ENDPOINTS, SAMPLE_TOKENS, CONFIG, build_headers

SAMPLE_REQUEST_JOIN_CLAN_HEX = CONFIG["sample_payloads_hex"]["request_join_clan"]
SAMPLE_QUIT_CLAN_HEX = CONFIG["sample_payloads_hex"]["quit_clan"]

def get_request_join_clan_request(auth_token: str | None = None, payload_hex: str = SAMPLE_REQUEST_JOIN_CLAN_HEX):
    token = auth_token or SAMPLE_TOKENS["clan_bearer"]
    return {
        "url": ENDPOINTS["request_join_clan"],
        "headers": build_headers(auth_token=token),
        "data": bytes.fromhex(payload_hex.replace(" ", "")),
    }

def get_quit_clan_request(auth_token: str | None = None, payload_hex: str = SAMPLE_QUIT_CLAN_HEX):
    token = auth_token or SAMPLE_TOKENS["clan_bearer"]
    return {
        "url": ENDPOINTS["quit_clan"],
        "headers": build_headers(auth_token=token),
        "data": bytes.fromhex(payload_hex.replace(" ", "")),
    }
