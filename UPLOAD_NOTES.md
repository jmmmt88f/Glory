# Upload notes

The existing project files at the repository root were left unchanged.

Added the missing test file and sanitized capture documentation under `captures/`.
Raw request/response bodies were intentionally omitted from this public repository copy because they may contain account identifiers, authentication/session material, or account-specific clan-action payloads. The three files in `captures/alternate_versions/` were duplicates of the corresponding request captures and were not uploaded separately. Python bytecode/cache files were also excluded.

The offline test suite checks configuration loading, payload lengths, capture-file presence, and that bearer credentials are not exposed. It does not authenticate, contact game servers, or execute clan actions.
