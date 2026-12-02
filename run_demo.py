"""Run a local portfolio demo using generated, fictional trades only."""
import json
import os
from pathlib import Path
import random
import threading
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import uvicorn
from public_site import ASSETS

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'demo_data'


def write(name, value):
    temporary = DATA / ('.' + name)
    temporary.write_text(json.dumps(value))
    temporary.replace(DATA / name)


def generate():
    DATA.mkdir(exist_ok=True)
    rng = random.Random(15)
    now = time.time()
    today = datetime.now(ZoneInfo('America/New_York')).replace(hour=0, minute=0, second=0, microsecond=0)
    assets = []
    for index, symbol in enumerate(ASSETS):
        rows = []
        for days in range(45):
            for hour in (0, 6, 12, 18):
                closed = (today - timedelta(days=days) + timedelta(hours=hour, minutes=5)).timestamp()
                if closed >= now:
                    continue
                size = rng.choice((5, 10, 20))
                entry = rng.uniform(.35, .65)
                exit_price = min(.98, max(.02, entry + rng.uniform(-.3, .38)))
                fee = .02 * size
                rows.append(dict(market=f'DEMO-{symbol}-{int(closed)}',status='CLOSED',side='yes' if rng.random()>.5 else 'no',
                                 bought=size,quantity=0,entry=entry,exit=exit_price,fees=fee,net_pnl=round((exit_price-entry)*size-fee,4),
                                 opened=closed-600,timestamp=closed-600,exit_timestamp=closed,exit_type='demo',market_result='demo'))
        rows.sort(key=lambda row: row['exit_timestamp'],reverse=True)
        write(f'history-{symbol}.json',dict(rows=rows,total=len(rows),updated_at=now))
        assets.append(dict(asset=symbol,healthy=True,state='Demo data',price=round(20+index*121.75,2),
                           open_positions=0,markets=[],trades=rows[:5],trades_stale=False,live_policy=dict(enabled=False,contracts=1)))
    return dict(updated_at=now,assets=assets,live_available=True,live_only=False,totals_complete=True)


def refresh(snapshot):
    snapshot['updated_at'] = time.time()
    write('view.json',snapshot)
    write('history-status.json',{symbol:snapshot['updated_at'] for symbol in ASSETS})


def main():
    snapshot = generate()
    refresh(snapshot)
    def loop():
        while True:
            time.sleep(5)
            refresh(snapshot)
    threading.Thread(target=loop,daemon=True).start()
    os.environ['SHOWCASE_DATA_DIR'] = str(DATA)
    uvicorn.run('public_site:create_app',factory=True,host='127.0.0.1',port=8080)


if __name__ == '__main__':
    main()
