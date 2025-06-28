from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_books():
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    cursor.execute("SELECT title, author, description, cover_image_url FROM books")
    books = cursor.fetchall()
    conn.close()
    return books

@app.route('/')
def index():
    books = get_books()
    return render_template('index.html', books=books)

if __name__ == '__main__':
    app.run(debug=True)