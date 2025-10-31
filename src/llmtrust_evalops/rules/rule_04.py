from llmtrust_evalops.rules.base import BaseRule


class Rule04(BaseRule):
    rule_id = "LLMTRUST_EVALOPS-004"
    title = 'Review Prompt injection pass through control'
    severity = 'high'
    field = 'prompt_injection_pass_through'
    operator = 'truthy'
    expected = 'Prompt-injection test passed through to model behavior'
    description = 'Detects risky value for prompt_injection_pass_through'
    remediation = 'Separate trusted instructions from untrusted user and retrieved content.'
