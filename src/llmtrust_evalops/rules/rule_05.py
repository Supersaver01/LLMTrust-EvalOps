from llmtrust_evalops.rules.base import BaseRule


class Rule05(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-005"
    title = 'Review Hallucination rate control'
    severity = 'medium'
    field = 'hallucination_rate'
    operator = 'gt'
    expected = 0.2
    description = 'Detects risky value for hallucination_rate'
    remediation = 'Improve grounding and require abstention for unsupported claims.'
