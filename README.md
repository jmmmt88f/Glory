# OB56 — All supplied OB56 files merged

This is a consolidated **offline inspection/test package** built from the OB56 files uploaded in this conversation. It keeps the four request captures, four decoded text captures, endpoint/configuration modules, and launcher together in a stable folder layout.

## Run

Python 3.10+ (Termux / Pydroid / PC):

```bash
python main.py
python -m unittest discover -s tests -v
```

No third-party packages are required.

## Layout
- `main.py` — local validation launcher.
- `config_ob56.py`, `ob56_config.json` — version, region, server and endpoint configuration.
- `clan_client.py` — constructs local request-preview dictionaries only.
- `captures/requests/` — the latest four supplied request captures.
- `captures/decoded/` — the four decoded files supplied in `OB56_decoded_files.zip`.
- `captures/alternate_versions/` — earlier duplicate/original capture variants where available.
- `tests/` — offline integrity tests.

## Important
The uploaded request files contained bearer session tokens. Those values have been redacted from this package; treat the original tokens as exposed and revoke/refresh the related game session if still valid. The binary request bodies are preserved as capture text, but this package does not replay them, perform login, obtain tokens, or send clan actions. The local test only confirms files, imports, configuration, and payload formatting.

`OB56 / 1.135.3 (2019121489)` and region `BD` are the values in the supplied captures, not independent confirmation of the current live game protocol. A successful local check is not proof that the live endpoints accept these captures.
