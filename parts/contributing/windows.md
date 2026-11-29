### Windows

- Install tools with `mise install`. Pins live in `.config/mise.toml`.
- Run `just drift` to compare installed tools with the pins. Minor mismatches fail.
- Recipes run in PowerShell on Windows and in Bash elsewhere. Avoid shell features that exist in only one of them.
- Windows checkouts turn into CRLF. Keep `.gitattributes` in place.
- `just` on PowerShell cannot use `set positional-arguments`.
- `mise` npm tools need mise 2026.11.3 or newer.
