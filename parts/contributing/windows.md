### Windows

- Install tools with `mise install`. Pins live in `.config/mise.toml`, including PowerShell 7.
- To install PowerShell 7 system-wide, run `winget install Microsoft.PowerShell`.
- Run `mise exec -- just check` to run the checks and `mise exec -- just drift` to compare installed tools with the pins. Minor mismatches fail.
- Command recipes use PowerShell on Windows and Bash elsewhere. Script recipes use Python through uv.
- Windows checkouts turn into CRLF. Keep `.gitattributes` in place.
- `just` on PowerShell cannot use `set positional-arguments`.
- `mise` npm tools need mise 2026.11.3 or newer.
