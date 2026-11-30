import json
import threading
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from embracing.server import Handler

class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        cls.base = f'http://127.0.0.1:{cls.server.server_port}'
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()
    def test_health(self):
        with urlopen(self.base+'/health') as r:
            self.assertEqual(json.load(r), {'status':'ok'})
    def test_matches(self):
        with urlopen(self.base+'/api/matches?id=p1') as r:
            self.assertEqual(json.load(r)[0]['id'], 'p2')
    def test_unknown(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(self.base+'/api/matches?id=missing')
        self.assertEqual(error.exception.code, 404)
        error.exception.close()
    def test_ui(self):
        with urlopen(self.base+'/') as r:
            self.assertIn(b'Embracing AI', r.read())
    def test_profiles(self):
        with urlopen(self.base+'/api/profiles') as r:
            self.assertEqual(len(json.load(r)), 4)
