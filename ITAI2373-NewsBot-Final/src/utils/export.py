import json
from pathlib import Path
def save_json(data,path):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p,'w',encoding='utf-8') as f:
        json.dump(data,f,indent=2,ensure_ascii=False)
    return str(p)
