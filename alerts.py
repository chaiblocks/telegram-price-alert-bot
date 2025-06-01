import json, os
def load_alerts():
    if not os.path.exists('data/alerts.json'): return {}
    with open('data/alerts.json', 'r') as f: return json.load(f)

def save_alerts(alerts):
    with open('data/alerts.json', 'w') as f: json.dump(alerts, f)

def add_alert(user_id, symbol, price): pass
