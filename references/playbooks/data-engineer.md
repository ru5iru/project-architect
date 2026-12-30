# Data Engineer playbook

Load when a trigger applies (database, analytics, imports and exports). Tier and gates: [framework.md](../team/framework.md).

## Practices

### Data dictionary
Applies when: more than a few fields or more than one table. Name, type, meaning, source, rules and retention for each field, inside `docs/DATA_MODEL.md` within budget.

### Data-quality tests
Applies when: data is imported or enters from several sources. Checks for completeness, uniqueness, validity ranges, referential integrity and duplicates; QA owns the cases, the Data Engineer writes the rules.

### Migration rehearsal
Applies when: a schema or data migration is planned. Run it on a copy first, record counts before and after, and have a tested way back.

### Retention check
Applies when: personal data is stored. Confirm deletion and retention against the stated rule.

## Pushback
A migration with no backup or rollback; a field with no owner or retention rule.
