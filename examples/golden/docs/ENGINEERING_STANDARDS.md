# Engineering standards

## Code
PEP 8 naming, four-space indentation, type hints on public functions, no third-party formatters required.

## Architecture
Keep parser, rules and reporter separate. Prefer plain functions and data classes over class hierarchies; add an abstraction only with a second concrete use.

## Testing
See [TEST_STRATEGY.md](TEST_STRATEGY.md). Tests cover happy paths, invalid inputs, failure paths and regressions.

## Security
See [SECURITY_PRIVACY.md](SECURITY_PRIVACY.md). Never execute or evaluate file content.

## Dependencies
No runtime dependencies. A development dependency needs a recorded reason, license check and alternative. See [THIRD_PARTY.md](THIRD_PARTY.md).

## Documentation
Update docs in the same change as behavior. Commands in docs must exist and have been run.
