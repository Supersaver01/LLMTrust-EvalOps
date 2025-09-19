from llmtrust_evalops.rules.base import BaseRule


class Rule06(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-006"
    title = 'Review Latency p95 ms control'
    severity = 'low'
    field = 'latency_p95_ms'
    operator = 'gt'
    expected = 5000
    description = 'Detects risky value for latency_p95_ms'
    remediation = 'Profile the serving path and set an explicit latency service objective.'
