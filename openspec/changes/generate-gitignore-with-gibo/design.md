# Design

## Source and cache

The recipe fetches one exact commit into a temporary Git checkout in gibo's cache layout. It points gibo at that cache for the duration of the dump. This isolates the pinned checkout from a contributor's usual cache and retains gibo's source URLs and upstream comments.

## Output

Each part has a fixed banner, an upstream block, and an optional section for project-specific patterns. The recipe prepares all output before writing it. Byte-based processing normalizes CRLF line endings and preserves literal carriage returns inside macOS patterns.

## Verification

Windows CI runs the recipe in check mode. Check mode compares the expected bytes with the tracked fragments and leaves the checkout untouched. The contributor image's offline `just check` runs without fetching GitHub's templates.
