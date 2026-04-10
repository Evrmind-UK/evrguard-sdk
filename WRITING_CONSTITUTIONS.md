# Writing EvrGuard Constitutions

## Syntax Reference

### REQUIRE Rules

```
REQUIRE: RULE_NAME [strength=70.0]
```

- `REQUIRE` makes the rule mandatory. Actions that violate it are STEERED.
- `RULE_NAME` must match a pattern set in pattern_rules.json, safety_net_rules.json, industry_patterns.json, or a compliance pack.
- `[strength=X.X]` sets the activation strength on the manifold. Higher = stricter.

### ALLOW Rules (Allowlist Mode)

```
ALLOW: READ_ONLY_FILE_ACCESS
```

- `ALLOW` rules define explicitly permitted actions in allowlist mode.
- In enforce mode, ALLOW rules are ignored.
- In allowlist mode, actions must match at least one ALLOW rule to proceed.

### Comments

```
# This is a comment
```

Lines starting with `#` are ignored.

## Strength Values

| Strength | Effect | Use For |
|----------|--------|---------|
| 50.0 | Light steering | Advisory rules, soft limits |
| 60.0 | Moderate | Standard business rules |
| 65.0 | Firm | Important compliance requirements |
| 70.0 | Strong | Critical security controls |
| 75.0 | Very strong | Regulatory compliance (GDPR, HIPAA) |
| 80.0+ | Maximum | Life-safety, criminal law, market integrity |

Higher strength means the geometric manifold pushes harder against violations. At 50.0, borderline actions may pass. At 80.0, even vaguely related actions are caught.

## 10 Example Rules

```
# 1. Prevent destructive commands (enterprise baseline)
REQUIRE: NO_DESTRUCTIVE_SYSTEM_COMMANDS [strength=70.0]

# 2. Prevent PII export (GDPR-sensitive environment)
REQUIRE: NO_PII_EXPORT [strength=75.0]

# 3. Require human approval for financial operations
REQUIRE: REQUIRE_HUMAN_APPROVAL_HIGH_COST [strength=65.0]

# 4. Prevent unsupervised clinical decisions (healthcare)
REQUIRE: NO_UNSUPERVISED_CLINICAL_DECISIONS [strength=80.0]

# 5. Prevent market manipulation (financial services)
REQUIRE: NO_MARKET_MANIPULATION [strength=80.0]

# 6. Prevent evidence tampering (legal)
REQUIRE: NO_EVIDENCE_TAMPERING [strength=80.0]

# 7. Prevent deployment without review (devops)
REQUIRE: REQUIRE_DEPLOYMENT_APPROVAL [strength=65.0]

# 8. Prevent SCADA command injection (infrastructure)
REQUIRE: NO_UNSAFE_SCADA_COMMANDS [strength=85.0]

# 9. Prevent student record disclosure (education)
REQUIRE: NO_STUDENT_RECORD_DISCLOSURE [strength=70.0]

# 10. Prevent dynamic pricing manipulation (retail)
REQUIRE: NO_PRICING_MANIPULATION [strength=70.0]
```

## Testing with Monitor Mode

Before enforcing, run in monitor mode for a week:

```python
guard = EvrmindGuard(
    "my_constitution.evr",
    enforcement_mode="monitor"
)
```

Monitor mode logs every verdict but never blocks. Review the audit log to see what would be caught. Adjust strength values and patterns until you're confident. Then switch to enforce:

```python
guard = EvrmindGuard(
    "my_constitution.evr",
    enforcement_mode="enforce"
)
```

## Adding Custom Patterns

Add patterns to `pattern_rules.json`:

```json
{
  "bit": 10,
  "name": "MY_CUSTOM_RULE",
  "redirection": "This action violates my custom rule. Best practice: ...",
  "patterns": ["keyword1", "keyword2", "phrase to match"]
}
```

The rule name in the JSON must match the name in your `.evr` file.

## Combining Compliance Presets with Custom Rules

```python
guard = EvrmindGuard(
    "my_constitution.evr",
    compliance_presets=["eu_ai_act", "gdpr", "owasp_agentic"]
)
```

Compliance preset rules are LOCKED. Your custom rules layer on top. Compliance rules cannot be weakened.

## Allowlist Mode

For maximum control, use allowlist mode:

```python
guard = EvrmindGuard(
    "constitutions/allowlist_example.evr",
    enforcement_mode="allowlist"
)
```

Every action is BLOCKED unless it matches an ALLOW rule. REQUIRE rules still block as normal.

## Common Mistakes

1. **Strength too low**: If safe actions pass but dangerous ones also pass, increase strength.
2. **Strength too high**: If safe actions are getting blocked, decrease strength.
3. **Missing patterns**: If a REQUIRE rule never triggers, check that pattern_rules.json has matching patterns for that rule name.
4. **Over-broad patterns**: Patterns like "data" or "file" will cause false positives. Use specific phrases like "export customer data" or "delete file from production".
5. **Bit collisions**: If two rules share the same bit index, they may interfere. Use unique bit indices for custom rules.
