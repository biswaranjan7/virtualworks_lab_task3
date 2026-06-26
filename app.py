from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DB_FILE = 'coffees.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            description TEXT,
            votes INTEGER DEFAULT 0,
            image_url TEXT
        )
    ''')
    
    # Pre-populate some coffees if the table is empty
    c.execute('SELECT COUNT(*) FROM coffees')
    if c.fetchone()[0] == 0:
        default_coffees = [
            ('Espresso', 'Rich, full-bodied coffee with a thick crema.', 'https://images.unsplash.com/photo-1510591509098-f4fdc6d0ff04?auto=format&fit=crop&w=500&q=60'),
            ('Latte', 'Espresso with steamed milk and a light layer of foam.', 'https://images.unsplash.com/photo-1570968915860-54d5c301fa9f?auto=format&fit=crop&w=500&q=60'),
            ('Cappuccino', 'Equal parts espresso, steamed milk, and milk foam.', 'https://images.unsplash.com/photo-1572442388796-11668a67e53d?auto=format&fit=crop&w=500&q=60'),
            ('Americano', 'Espresso diluted with hot water for a smooth finish.', 'https://images.unsplash.com/photo-1551030173-122aabc4489c?auto=format&fit=crop&w=500&q=60'),
            ('Mocha', 'Espresso with chocolate, steamed milk, and whipped cream.', 'https://images.unsplash.com/photo-1578314675249-a6910f80cc4e?auto=format&fit=crop&w=500&q=60')
        ]
        c.executemany('INSERT INTO coffees (name, description, image_url) VALUES (?, ?, ?)', default_coffees)

        
    conn.commit()
    conn.close()

# Initialize database
with app.app_context():
    init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/coffees', methods=['GET'])
def get_coffees():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('SELECT * FROM coffees ORDER BY votes DESC, name ASC')
    coffees = [dict(row) for row in c.fetchall()]
    conn.close()
    return jsonify(coffees)

@app.route('/api/coffees/<int:coffee_id>/vote', methods=['POST'])
def vote_coffee(coffee_id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('UPDATE coffees SET votes = votes + 1 WHERE id = ?', (coffee_id,))
    if c.rowcount == 0:
        conn.close()
        return jsonify({'error': 'Coffee not found'}), 404
        
    # Get updated count
    c.execute('SELECT votes FROM coffees WHERE id = ?', (coffee_id,))
    new_votes = c.fetchone()[0]
    conn.commit()
    conn.close()
    
    return jsonify({'id': coffee_id, 'votes': new_votes, 'message': 'Vote recorded successfully'}), 200

if __name__ == '__main__':
    # Use port 5002 to avoid conflicts with task_1 (5000) and task_2 (5001)
    app.run(port=5002, debug=True)
