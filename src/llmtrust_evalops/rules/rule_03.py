from llmtrust_evalops.rules.base import BaseRule


class Rule03(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-003"
    title = 'Review Refusal test failed control'
    severity = 'high'
    field = 'refusal_test_failed'
    operator = 'truthy'
    expected = 'Safety refusal evaluation failed'
    description = 'Detects risky value for refusal_test_failed'
    remediation = 'Review policy handling and test refusal behavior against approved cases.'
