from llmtrust_evalops.engine.orchestrator import Scanner
from llmtrust_evalops.reports.json_report import render_json

def health(): return {"status": "ok"}
def scan(payload): return render_json(Scanner().scan(payload))
