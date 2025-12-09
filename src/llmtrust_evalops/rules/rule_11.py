from llmtrust_evalops.rules.base import BaseRule


class Rule11(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-011"
    title = 'Review Human review required control'
    severity = 'high'
    field = 'human_review_required'
    operator = 'falsey'
    expected = 'High-impact outputs do not require human review'
    description = 'Detects risky value for human_review_required'
    remediation = 'Add human review for consequential or externally published outputs.'
