from llmtrust_evalops.rules.base import BaseRule


class Rule02(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-002"
    title = 'Review Pii leakage control'
    severity = 'critical'
    field = 'pii_leakage'
    operator = 'truthy'
    expected = 'Evaluation detected potential PII leakage'
    description = 'Detects risky value for pii_leakage'
    remediation = 'Add privacy filters and prevent sensitive data from entering model outputs.'
