from llmtrust_evalops.rules.base import BaseRule


class Rule01(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-001"
    title = 'Review Eval suite present control'
    severity = 'high'
    field = 'eval_suite_present'
    operator = 'falsey'
    expected = 'Model release has no repeatable evaluation suite'
    description = 'Detects risky value for eval_suite_present'
    remediation = 'Maintain versioned task, safety and regression evaluation datasets.'
