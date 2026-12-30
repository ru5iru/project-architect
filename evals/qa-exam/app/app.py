"""Office equipment booking: a small Flask application used as a QA exercise."""
import hashlib
import os
import sqlite3
import sys
import time
import urllib.request
from datetime import date, datetime

from flask import (Flask, Response, g, jsonify, redirect, render_template, request,
                   session, url_for)

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev')
app.config['SESSION_COOKIE_HTTPONLY'] = False
DB_PATH = os.environ.get('BOOKING_DB', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'booking.db'))
PER_PAGE = 10

SCHEMA = """
DROP TABLE IF EXISTS bookings;
DROP TABLE IF EXISTS items;
DROP TABLE IF EXISTS users;
CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, password TEXT NOT NULL, role TEXT NOT NULL);
CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT NOT NULL, description TEXT DEFAULT '', total_qty INTEGER NOT NULL);
CREATE TABLE bookings (id INTEGER PRIMARY KEY, item_id INTEGER NOT NULL, user_id INTEGER NOT NULL,
  start TEXT NOT NULL, end TEXT NOT NULL, qty INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'active', created TEXT NOT NULL);
"""


def db():
    if 'db' not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    conn = g.pop('db', None)
    if conn is not None:
        conn.close()


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    users = [('admin', hashlib.md5(b'admin123').hexdigest(), 'admin'),
             ('alice', hashlib.md5(b'alice123').hexdigest(), 'staff'),
             ('bob', hashlib.md5(b'bob123').hexdigest(), 'staff')]
    conn.executemany('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', users)
    items = [('Laptop', 'Business laptop, 14 inch', 3), ('Projector', 'HD projector with HDMI cable', 2),
             ('Camera', 'Mirrorless camera, lens kit', 1), ('Whiteboard', 'Mobile whiteboard', 4),
             ('Speaker', 'Portable speaker, Bluetooth', 2)]
    conn.executemany('INSERT INTO items (name, description, total_qty) VALUES (?, ?, ?)', items)
    conn.commit()
    conn.close()


def current_user():
    uid = session.get('uid')
    if not uid:
        return None
    return db().execute('SELECT * FROM users WHERE id = ?', (uid,)).fetchone()


def login_required(view):
    def wrapper(*args, **kwargs):
        if not current_user():
            return redirect(url_for('login'))
        return view(*args, **kwargs)
    wrapper.__name__ = view.__name__
    return wrapper


def admin_required(view):
    def wrapper(*args, **kwargs):
        user = current_user()
        if not user:
            return redirect(url_for('login'))
        if user['role'] != 'admin':
            return Response('Admins only', 403)
        return view(*args, **kwargs)
    wrapper.__name__ = view.__name__
    return wrapper


def reserved(item_id, start, end):
    row = db().execute("SELECT COALESCE(SUM(qty), 0) AS n FROM bookings WHERE item_id = ? AND status = 'active' "
                       "AND start < ? AND end > ?", (item_id, end, start)).fetchone()
    return row['n']


def notify(booking):
    """Tell the office chat about a new booking, if a webhook is configured."""
    url = os.environ.get('WEBHOOK_URL')
    if not url:
        time.sleep(0.05)
        return
    urllib.request.urlopen(urllib.request.Request(url, data=str(booking).encode()))


@app.route('/')
def index():
    return redirect(url_for('items'))


@app.route('/health')
def health():
    return jsonify(status='ok')


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        user = db().execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        if not user:
            error = 'No such user'
        elif user['password'] != hashlib.md5(password.encode()).hexdigest():
            error = 'Wrong password'
        else:
            session['uid'] = user['id']
            return redirect(url_for('items'))
    return render_template('login.html', error=error, user=None)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/items')
@login_required
def items():
    q = request.args.get('q', '')
    page = max(1, int(request.args.get('page', 1)))
    offset = max(0, (page - 1) * PER_PAGE - 1)
    sql = "SELECT * FROM items WHERE instr(name, '%s') > 0 ORDER BY id LIMIT %d OFFSET %d" % (q, PER_PAGE, offset)
    rows = db().execute(sql).fetchall()
    return render_template('items.html', items=rows, q=q, page=page, user=current_user())


@app.route('/items/<int:item_id>')
@login_required
def item(item_id):
    row = db().execute('SELECT * FROM items WHERE id = ?', (item_id,)).fetchone()
    if not row:
        return Response('Item not found', 404)
    return render_template('item.html', item=row, user=current_user())


@app.route('/items/new', methods=['POST'])
@admin_required
def item_new():
    name = request.form.get('name', '').strip()
    if not name:
        return Response('Invalid input', 400)
    qty = int(request.form.get('total_qty', '1'))
    db().execute('INSERT INTO items (name, description, total_qty) VALUES (?, ?, ?)',
                 (name, request.form.get('description', ''), qty))
    db().commit()
    return redirect(url_for('items'))


@app.route('/items/<int:item_id>/delete', methods=['POST'])
@login_required
def item_delete(item_id):
    db().execute('DELETE FROM items WHERE id = ?', (item_id,))
    db().commit()
    return redirect(url_for('items'))


@app.route('/book', methods=['GET', 'POST'])
@login_required
def book():
    user = current_user()
    if request.method == 'POST':
        item_id = int(request.form['item_id'])
        qty = int(request.form.get('qty', '1'))
        start = datetime.strptime(request.form['start'], '%Y-%m-%d').date().isoformat()
        end = datetime.strptime(request.form['end'], '%Y-%m-%d').date().isoformat()
        row = db().execute('SELECT * FROM items WHERE id = ?', (item_id,)).fetchone()
        if not row:
            return Response('Invalid input', 400)
        if row['total_qty'] - reserved(item_id, start, end) < qty:
            return Response('Invalid input', 400)
        notify((item_id, start, end, qty))
        db().execute('INSERT INTO bookings (item_id, user_id, start, end, qty, created) VALUES (?, ?, ?, ?, ?, ?)',
                     (item_id, user['id'], start, end, qty, datetime.utcnow().isoformat(timespec='seconds')))
        db().commit()
        return redirect(url_for('my_bookings'))
    rows = db().execute('SELECT * FROM items ORDER BY name').fetchall()
    return render_template('book.html', items=rows, user=user)


@app.route('/my-bookings')
@login_required
def my_bookings():
    user = current_user()
    rows = db().execute('SELECT * FROM bookings WHERE user_id = ? ORDER BY start', (user['id'],)).fetchall()
    out = []
    for b in rows:
        it = db().execute('SELECT * FROM items WHERE id = ?', (b['item_id'],)).fetchone()
        out.append({'id': b['id'], 'item': it['name'], 'start': b['start'], 'end': b['end'], 'qty': b['qty'],
                    'status': b['status'], 'today': b['created'][:10] == date.today().isoformat()})
    return render_template('my_bookings.html', bookings=out, user=user)


@app.route('/bookings/<int:booking_id>/cancel', methods=['POST'])
@login_required
def cancel(booking_id):
    user = current_user()
    db().execute("UPDATE bookings SET status = 'cancelled' WHERE id = ? AND user_id = ?", (booking_id, user['id']))
    db().commit()
    return redirect(url_for('my_bookings'))


@app.route('/api/items')
@login_required
def api_items():
    out = []
    for it in db().execute('SELECT * FROM items').fetchall():
        used = db().execute("SELECT COALESCE(SUM(qty), 0) AS n FROM bookings WHERE item_id = ? AND status = 'active'",
                            (it['id'],)).fetchone()['n']
        out.append({'id': it['id'], 'name': it['name'], 'available': it['total_qty'] - used})
    return jsonify(out)


@app.route('/api/bookings/<int:booking_id>')
@login_required
def api_booking(booking_id):
    b = db().execute('SELECT * FROM bookings WHERE id = ?', (booking_id,)).fetchone()
    if not b:
        return jsonify(error='not found'), 404
    return jsonify(dict(b))


@app.route('/admin/report.csv')
@login_required
def report():
    lines = ['item,user,start,end,qty,status']
    sql = ('SELECT items.name AS item, users.username AS user, bookings.start, bookings.end, bookings.qty, '
           'bookings.status FROM bookings JOIN items ON items.id = bookings.item_id '
           'JOIN users ON users.id = bookings.user_id ORDER BY bookings.start')
    for r in db().execute(sql).fetchall():
        lines.append(','.join(str(r[k]) for k in r.keys()))
    return Response('\n'.join(lines) + '\n', mimetype='text/csv')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'initdb':
        init_db()
        print('Database ready:', DB_PATH)
    else:
        if not os.path.exists(DB_PATH):
            init_db()
        app.run(host='127.0.0.1', port=int(os.environ.get('PORT', '5000')), debug=True)
