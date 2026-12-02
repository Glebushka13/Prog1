
import json

def ielade_jautajumus(fails="66_jautajumi.json"):
    with open(fails, "r", encoding="utf-8-sig") as f:
        return json.load(f)
