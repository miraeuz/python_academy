from pathlib import Path
import json

def load():
    return json.loads(Path(__file__).with_name('bank.json').read_text())
