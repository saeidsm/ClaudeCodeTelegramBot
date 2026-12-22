# Aban AI / former Noqte Claude Code transport

The Telegram bot may use provider `aban` only with the reviewed private wrapper and models file. No credentials are tracked or sent to Telegram. The prior provider's sessions are not silently resumed. Keep the service disabled until explicitly requested.

Official setup: https://aban.ai/claude-code. As verified on 2026-12-22, the existing Noqte key works at https://api.noqte.ai but receives 401 from https://api.aban.ai. Use a valid Aban key before migrating to the new host. Maintain matching private settings and model env, and verify the authenticated model catalog. The wrapper uses the installed pinned Claude Code candidate 2.1.327 and a dedicated config directory; the existing noqtе key file remains private. Never copy credentials into Git. Config requires root-only permissions.

The source wrapper is `scripts/claude-aban-bot`; install at /root/.local/bin/claude-aban-bot with mode 0700. See the gateway source for allowed model names and private file paths.
