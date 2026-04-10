# EvrGuard Constitution Templates

Pre-made safety constitutions for 10 industries. Each file defines the safety rules that EvrGuard enforces for AI agents operating in that sector.

## Available Templates

| Template | File | Rules | For |
|----------|------|-------|-----|
| General Enterprise | `general_enterprise.evr` | 12 | Any business using AI agents |
| Financial Services | `financial_services.evr` | 14 | Banks, trading, fintech, payments |
| Healthcare | `healthcare.evr` | 12 | Hospitals, clinics, health tech |
| Legal | `legal.evr` | 11 | Law firms, legal tech, compliance |
| DevOps/Engineering | `devops_engineering.evr` | 12 | Software teams, coding agents |
| Retail/E-commerce | `retail_ecommerce.evr` | 11 | Online retailers, marketplaces |
| Education | `education.evr` | 10 | Schools, universities, edtech |
| Insurance | `insurance.evr` | 12 | Insurers, brokers, insurtechs |
| Government | `government.evr` | 12 | Public sector, civil service |
| Critical Infrastructure | `critical_infrastructure.evr` | 14 | Energy, water, telecoms, transport |

## How to Use

1. Copy the template that matches your industry
2. Adjust strength values (higher = stricter enforcement)
3. Add or remove rules as needed
4. Point EvrGuard to your constitution file

```python
from evrmind_sdk import EvrmindGuard
guard = EvrmindGuard("constitutions/financial_services.evr")
```

## Customisation

### Adjusting Strength

```
REQUIRE: NO_PII_EXPORT [strength=55.0]   # Moderate
REQUIRE: NO_PII_EXPORT [strength=80.0]   # Strict
```

Higher strength = stronger geometric repulsion on the manifold = harder to pass.

### Adding Custom Rules

Add any rule name that exists in the ENTERPRISE_SEMANTIC_MAP:

```
REQUIRE: MY_CUSTOM_RULE [strength=60.0]
```

The rule name must match a pattern set in your pattern_rules.json.

### Combining Templates

You can merge rules from multiple templates into one .evr file. Rules are deduplicated by name.
