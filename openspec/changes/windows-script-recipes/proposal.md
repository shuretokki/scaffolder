## Why

Rendered projects expose different recipes on Windows and Unix. Native Windows also needs PowerShell 7 to run the shared shell recipes. See [issue #97](https://github.com/shuretokki/scaffolder/issues/97).

## What Changes

- Give `hooks`, `clean`, `drift` and `reuse` one Python script body each.
- Pin PowerShell in the native tool configuration and document the Windows setup.
- Ignore `node_modules/` in every rendered yamllint configuration.
- Verify recipe visibility and execution on Linux and Windows.

## Capabilities

### New Capabilities

- None.

### Modified Capabilities

- `rendered-toolchain` adds native Windows recipe parity.
- `clean-recipe` uses the same cleanup targets on both platforms.

## Impact

- Existing projects receive the changes through `copier update`.
- The Nix development image remains the canonical check environment.
