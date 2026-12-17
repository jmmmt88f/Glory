# OB56 project - organized layout

## File placement
Keep these files together in the same project directory. The Python modules use relative-to-project configuration loading, so moving one module into a different folder without updating imports can cause `ModuleNotFoundError` or missing-config errors.

- `main.py` — safe local startup/check command.
- `config_ob56.py` — loads the JSON settings and builds request headers.
- `ob56_config.json` — OB56 version, endpoints, regions, server metadata, and captured payload bytes.
- `clan_client.py` — prepares RequestJoinClan and QuitClan request dictionaries.
- `requirements.txt` — documents that no third-party packages are required.
- `OB56_Merged_Summary.md` — captured endpoint/server summary.

## Run
Use Python 3.10 or newer:

```bash
python main.py
```

On Termux, use:

```bash
pkg install python -y
python main.py
```

## Authentication
Captured bearer tokens were intentionally blanked in `ob56_config.json` while preserving both token keys and all other configuration fields. Do not reuse expired/captured session tokens. Set your own valid token in the environment variable `OB56_AUTH_TOKEN` when you have one legitimately obtained. Never paste it into public logs or share it.

## Important limits
This archive is a configuration/helper package, not a complete game client. It does not implement the full MajorLogin/GetLoginData protobuf flow, token acquisition, or a complete clan workflow. `main.py` only checks local imports/configuration and does not contact game servers or change any account/clan data. The captured endpoint and payload values are not proof that the service still accepts them.

## Version status
The included configuration says `OB56` / `1.135.3`. That is the version represented by the supplied files. It is not a claim that every endpoint, payload, or protocol detail is verified against the live service.
