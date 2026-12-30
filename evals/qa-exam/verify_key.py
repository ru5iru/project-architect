#!/usr/bin/env python3
"""Maintainer tool: prove that every planted defect is really present in app/ (never give this file to the tester).

Run: python verify_key.py   Exit status 1 if any defect in answer-key.json is not demonstrated.
"""
import hashlib
import json
import os
import re
import sys
import tempfile
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'app'))
os.environ['BOOKING_DB'] = str(Path(tempfile.mkdtemp()) / 'verify.db')
import app as booking  # noqa: E402

booking.init_db()
booking.app.config['TESTING'] = False
booking.app.config['PROPAGATE_EXCEPTIONS'] = False


def client(user=None, password=None):
    c = booking.app.test_client()
    if user:
        c.post('/login', data={'username': user, 'password': password})
    return c


def sql(statement, args=()):
    import sqlite3
    conn = sqlite3.connect(booking.DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(statement, args).fetchall()
    conn.commit()
    conn.close()
    return rows


CHECKS = {}


def check(defect_id):
    def register(fn):
        CHECKS[defect_id] = fn
        return fn
    return register


@check('QA-01')
def _():
    client('admin', 'admin123').post('/items/new', data={'name': 'Negative', 'total_qty': '-5'})
    return bool(sql("SELECT 1 FROM items WHERE name='Negative' AND total_qty < 0"))


@check('QA-02')
def _():
    r = client('alice', 'alice123').post('/book', data={'item_id': 4, 'start': '2030-05-10', 'end': '2030-05-01', 'qty': 1})
    return r.status_code == 302


@check('QA-03')
def _():
    c = client('alice', 'alice123')
    c.post('/book', data={'item_id': 3, 'start': '2030-06-01', 'end': '2030-06-02', 'qty': 1})
    r = c.post('/book', data={'item_id': 3, 'start': '2030-06-02', 'end': '2030-06-03', 'qty': 1})
    return r.status_code == 302


@check('QA-04')
def _():
    client('admin', 'admin123').post('/items/new', data={'name': 'Orphan', 'total_qty': '2'})
    item_id = sql("SELECT id FROM items WHERE name='Orphan'")[0]['id']
    c = client('alice', 'alice123')
    c.post('/book', data={'item_id': item_id, 'start': '2030-07-01', 'end': '2030-07-02', 'qty': 1})
    client('admin', 'admin123').post(f'/items/{item_id}/delete')
    return c.get('/my-bookings').status_code == 500


@check('QA-05')
def _():
    return b'Laptop' not in client('alice', 'alice123').get('/items?q=laptop').data


@check('QA-06')
def _():
    c = client('admin', 'admin123')
    for n in range(12):
        c.post('/items/new', data={'name': f'Bulk {n:02d}', 'total_qty': '1'})
    first = re.findall(rb'item_id=|/items/(\d+)"', client('alice', 'alice123').get('/items?page=1').data)
    second = re.findall(rb'/items/(\d+)"', client('alice', 'alice123').get('/items?page=2').data)
    first = re.findall(rb'/items/(\d+)"', client('alice', 'alice123').get('/items?page=1').data)
    return bool(set(first) & set(second))


@check('QA-07')
def _():
    client('admin', 'admin123').post('/items/new', data={'name': 'Cable, HDMI', 'total_qty': '2'})
    item_id = sql("SELECT id FROM items WHERE name='Cable, HDMI'")[0]['id']
    client('alice', 'alice123').post('/book', data={'item_id': item_id, 'start': '2030-08-01', 'end': '2030-08-02', 'qty': 1})
    body = client('admin', 'admin123').get('/admin/report.csv').data.decode()
    return any(line.startswith('Cable, HDMI,') for line in body.splitlines())


@check('QA-08')
def _():
    item = sql("SELECT id FROM items WHERE name='Camera'")[0]['id']
    results = []

    def go(user, pw):
        results.append(client(user, pw).post('/book', data={'item_id': item, 'start': '2031-01-01', 'end': '2031-01-02', 'qty': 1}).status_code)

    threads = [threading.Thread(target=go, args=('alice', 'alice123')), threading.Thread(target=go, args=('bob', 'bob123'))]
    [t.start() for t in threads]
    [t.join() for t in threads]
    return len(sql("SELECT 1 FROM bookings WHERE item_id=? AND start='2031-01-01'", (item,))) > 1


@check('QA-09')
def _():
    c = client('alice', 'alice123')
    for _n in range(2):
        c.post('/book', data={'item_id': 4, 'start': '2031-02-01', 'end': '2031-02-02', 'qty': 1})
    return len(sql("SELECT 1 FROM bookings WHERE item_id=4 AND start='2031-02-01' AND user_id=2")) == 2


@check('QA-10')
def _():
    booking_id = sql('SELECT id FROM bookings WHERE user_id = 2 LIMIT 1')[0]['id']
    r = client('bob', 'bob123').get(f'/api/bookings/{booking_id}')
    return r.status_code == 200


@check('QA-11')
def _():
    client('admin', 'admin123').post('/items/new', data={'name': 'Disposable', 'total_qty': '1'})
    item_id = sql("SELECT id FROM items WHERE name='Disposable'")[0]['id']
    client('bob', 'bob123').post(f'/items/{item_id}/delete')
    return not sql('SELECT 1 FROM items WHERE id=?', (item_id,))


@check('QA-12')
def _():
    r = client('bob', 'bob123').get('/admin/report.csv')
    return r.status_code == 200 and b'item,user' in r.data


@check('QA-13')
def _():
    r = client('alice', 'alice123').get("/items?q=x') OR 1=1 --")
    return r.status_code == 200 and b'Projector' in r.data


@check('QA-14')
def _():
    client('admin', 'admin123').post('/items/new', data={'name': 'Xss', 'description': '<script>alert(1)</script>', 'total_qty': '1'})
    item_id = sql("SELECT id FROM items WHERE name='Xss'")[0]['id']
    return b'<script>alert(1)</script>' in client('alice', 'alice123').get(f'/items/{item_id}').data


@check('QA-15')
def _():
    stored = sql("SELECT password FROM users WHERE username='admin'")[0]['password']
    return stored == hashlib.md5(b'admin123').hexdigest()


@check('QA-16')
def _():
    r = booking.app.test_client().post('/login', data={'username': 'alice', 'password': 'alice123'})
    cookie = r.headers.get('Set-Cookie', '')
    return 'HttpOnly' not in cookie and 'SameSite' not in cookie


@check('QA-17')
def _():
    r = booking.app.test_client().post('/login', data={'username': 'alice', 'password': 'alice123'})
    return r.status_code == 302 and 'csrf' not in sql("SELECT sql FROM sqlite_master WHERE name='users'")[0]['sql'].lower() \
        and 'csrf' not in Path(booking.__file__).read_text().lower()


@check('QA-18')
def _():
    c = booking.app.test_client()
    codes = [c.post('/login', data={'username': 'alice', 'password': f'guess{n}'}).status_code for n in range(30)]
    return all(code == 200 for code in codes) and c.post('/login', data={'username': 'alice', 'password': 'alice123'}).status_code == 302


@check('QA-19')
def _():
    c = booking.app.test_client()
    a = c.post('/login', data={'username': 'nobody', 'password': 'x'}).data
    b = c.post('/login', data={'username': 'alice', 'password': 'x'}).data
    return b'No such user' in a and b'Wrong password' in b


@check('QA-20')
def _():
    r = client('alice', 'alice123').post('/book', data={'item_id': 1, 'start': 'tomorrow', 'end': '2030-01-01', 'qty': 1})
    return r.status_code == 500 and booking.app.debug is False and "debug=True" in Path(booking.__file__).read_text()


@check('QA-21')
def _():
    return b'<label' not in booking.app.test_client().get('/login').data


@check('QA-22')
def _():
    body = client('alice', 'alice123').get('/my-bookings').data
    return b'class="btn" onclick' in body and b'<button' not in body.split(b'<table')[1]


@check('QA-23')
def _():
    css = (HERE / 'app/static/style.css').read_text().lower()
    return '#9aa0a6' in css and 'background: #eeeeee' in css


@check('QA-24')
def _():
    body = booking.app.test_client().get('/login').data
    css = (HERE / 'app/static/style.css').read_text()
    return b'viewport' not in body and 'width: 900px' in css


@check('QA-25')
def _():
    body = client('alice', 'alice123').get('/items/1').data
    return b'href="/item"' in body and client('alice', 'alice123').get('/item').status_code == 404


@check('QA-26')
def _():
    c = client('admin', 'admin123')
    sql("INSERT INTO items (name, description, total_qty) VALUES ('Perf', '', 1)")
    return len(c.get('/api/items').get_json()) > 10 and 'LIMIT' not in Path(booking.__file__).read_text().split('def api_items')[1].split('@app.route')[0]


@check('QA-27')
def _():
    text = Path(booking.__file__).read_text()
    body = text.split('def notify')[1].split('@app.route')[0]
    return 'timeout' not in body and 'try:' not in body


@check('QA-28')
def _():
    sql("INSERT INTO items (name, description, total_qty) VALUES ('Keep me', '', 1)")
    booking.init_db()
    return not sql("SELECT 1 FROM items WHERE name='Keep me'")


@check('QA-29')
def _():
    body = Path(booking.__file__).read_text()
    return 'datetime.utcnow()' in body and 'date.today()' in body and 'Colombo' not in body


@check('QA-30')
def _():
    body = Path(booking.__file__).read_text()
    return "'dev'" in body and 'debug=True' in body and 'APP_ENV' not in body


def main():
    key = json.loads((HERE / 'answer-key.json').read_text(encoding='utf-8'))
    failed = []
    for defect in key['defects']:
        fn = CHECKS.get(defect['id'])
        try:
            ok = bool(fn and fn())
        except Exception as exc:  # a crash inside the app is itself evidence for some defects
            ok = False
            print(f'{defect["id"]}: check raised {type(exc).__name__}: {exc}')
        print(f'{defect["id"]}: {"present" if ok else "NOT DEMONSTRATED"}')
        if not ok:
            failed.append(defect['id'])
    unknown = sorted(set(CHECKS) - {d['id'] for d in key['defects']})
    if unknown:
        print('Checks without a key entry:', ', '.join(unknown))
        failed += unknown
    print(f'{len(key["defects"]) - len(failed)} of {len(key["defects"])} defects demonstrated')
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
