from llmtrust_evalops.rules.base import BaseRule


class Rule10(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-010"
    title = 'Review Output schema validation control'
    severity = 'medium'
    field = 'output_schema_validation'
    operator = 'falsey'
    expected = 'Structured model output is not schema-validated'
    description = 'Detects risky value for output_schema_validation'
    remediation = 'Validate generated structured output before downstream use.'
