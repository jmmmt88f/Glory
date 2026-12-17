"""OB56 project launcher: validates local configuration without contacting game servers."""
from config_ob56 import CONFIG, ENDPOINTS, build_headers
from clan_client import get_request_join_clan_request, get_quit_clan_request


def main():
    print("=" * 48)
    print("OB56 project - local configuration check")
    print("=" * 48)
    print(f"Release: {CONFIG['release_version']}")
    print(f"Client version: {CONFIG['client_version']} ({CONFIG['client_version_code']})")
    print(f"Region: {CONFIG['region']}")
    print("Endpoints:")
    for name, url in ENDPOINTS.items():
        print(f"  {name}: {url}")
    join_req = get_request_join_clan_request()
    quit_req = get_quit_clan_request()
    print(f"RequestJoinClan payload: {len(join_req['data'])} bytes")
    print(f"QuitClan payload: {len(quit_req['data'])} bytes")
    print("\nOK: files imported and configuration loaded.")
    print("This check does not send requests or perform clan actions.")
    print("Set OB56_AUTH_TOKEN in your environment before using authenticated helpers.")


if __name__ == '__main__':
    main()
