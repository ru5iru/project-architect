# Interface contracts

Purpose: the exact shapes, errors and examples of each public interface.
Update when: an interface, input, output or error changes.

## Public interfaces
For each interface: purpose, inputs, outputs, validation rules, errors, and a synthetic example.

### {{INTERFACE_NAME}}
- Purpose: {{PURPOSE}}
- Input: {{INPUT_SHAPE_AND_VALIDATION}}
- Output: {{OUTPUT_SHAPE}}
- Errors: {{ERROR_CODES_AND_WHEN}}
- Example (synthetic data only):

```text
{{SAMPLE_INPUT_AND_OUTPUT}}
```

## Internal boundaries
{{CONTRACTS_BETWEEN_COMPONENTS}}

## Compatibility and versioning
{{HOW_CHANGES_ARE_VERSIONED_OR_NOT_APPLICABLE}}

Acceptable to keep minimal when: there is a single entry point. Document it and its error behavior.
