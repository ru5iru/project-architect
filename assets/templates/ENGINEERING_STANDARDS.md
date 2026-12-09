# Engineering standards

Specialize each section for the chosen stack; delete rules that do not apply and say why.

## Code
{{STYLE_FORMATTING_NAMING_AND_TOOLS}}

## Architecture
{{BOUNDARIES_DEPENDENCY_DIRECTION_AND_WHEN_TO_ABSTRACT}} Prefer the simplest design that meets confirmed requirements; justify each pattern in the learning record.

## Testing
See [TEST_STRATEGY.md](TEST_STRATEGY.md). Tests cover happy paths, invalid inputs, failure paths and regressions.

## Security
See [SECURITY_PRIVACY.md](SECURITY_PRIVACY.md). Validate at trust boundaries; no secrets in source; least privilege.

## Dependencies
Add a dependency only with a recorded reason, license check and alternative considered. See [THIRD_PARTY.md](THIRD_PARTY.md).

## Documentation
Update docs in the same change as behavior. Commands in docs must exist and have been run.
