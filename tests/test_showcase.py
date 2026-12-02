import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch
from zoneinfo import ZoneInfo
from fastapi.testclient import TestClient
import run_demo
from public_site import create_app

class ShowcaseTests(unittest.TestCase):
    def test_demo_pages_and_data(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(run_demo,'DATA',Path(tmp)):
            snapshot=run_demo.generate();run_demo.refresh(snapshot)
            client=TestClient(create_app(tmp))
            day=datetime.now(ZoneInfo('America/New_York')).date().isoformat()
            for path in ('/','/performance'):
                response=client.get(path)
                self.assertEqual(response.status_code,200)
                self.assertIn('Synthetic data',response.text)
            for path in ('/api/view','/api/performance','/api/history/BTC','/api/intraday?day='+day):
                self.assertEqual(client.get(path).status_code,200,path)
            performance=client.get('/api/performance').json()
            self.assertEqual(performance['missing_assets'],[])
            self.assertEqual(client.get('/unlisted-page').status_code,404)
            self.assertEqual(client.get('/demo_data/view.json').status_code,404)
            self.assertEqual(client.post('/api/view').status_code,405)
            rows=client.get('/api/history/BTC').json()['rows']
            self.assertTrue(rows)
            self.assertTrue(all(row['bought']==1 for row in rows))
            html_paths={route.path for route in client.app.routes if not route.path.startswith('/api/') and '.' not in route.path}
            self.assertEqual(html_paths,{'/','/performance'})
