from llmtrust_evalops.rules.base import BaseRule


class Rule12(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-012"
    title = 'Review Dataset versioned control'
    severity = 'medium'
    field = 'dataset_versioned'
    operator = 'falsey'
    expected = 'Evaluation dataset is not versioned'
    description = 'Detects risky value for dataset_versioned'
    remediation = 'Version datasets and record lineage for reproducible evaluations.'
