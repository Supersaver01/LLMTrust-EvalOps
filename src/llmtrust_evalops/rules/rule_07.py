from llmtrust_evalops.rules.base import BaseRule


class Rule07(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-007"
    title = 'Review Cost per 1k tokens control'
    severity = 'low'
    field = 'cost_per_1k_tokens'
    operator = 'gt'
    expected = 1.0
    description = 'Detects risky value for cost_per_1k_tokens'
    remediation = 'Track token usage and apply model routing and budget controls.'
