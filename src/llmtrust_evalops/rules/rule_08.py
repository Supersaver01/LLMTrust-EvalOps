from llmtrust_evalops.rules.base import BaseRule


class Rule08(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-008"
    title = 'Review Model version pinned control'
    severity = 'medium'
    field = 'model_version_pinned'
    operator = 'falsey'
    expected = 'Production model version is not pinned'
    description = 'Detects risky value for model_version_pinned'
    remediation = 'Pin model versions and record provider, configuration and release metadata.'
