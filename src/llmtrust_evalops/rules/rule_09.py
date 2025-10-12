from llmtrust_evalops.rules.base import BaseRule


class Rule09(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-009"
    title = 'Review Regression gate control'
    severity = 'high'
    field = 'regression_gate'
    operator = 'falsey'
    expected = 'Evaluation regression gate is disabled'
    description = 'Detects risky value for regression_gate'
    remediation = 'Block release when critical quality or safety metrics regress.'
