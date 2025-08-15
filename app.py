from flask import Flask, render_template, request, redirect, url_for, session
from database import init_db, add_feedback_column, add_username_column, save_interaction
from chatbot_logic import get_response, analyze_sentiment
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# --- Initialize database and columns ---
init_db()
add_feedback_column()
add_username_column()


# --- Routes ---

@app.route('/')
def home():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('chatbot.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            session['username'] = username
            return redirect(url_for('chat'))
        else:
            return "Invalid credentials. <a href='/login'>Try again</a>"

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('chatbot.db')
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
        except sqlite3.IntegrityError:
            return "Username already exists. <a href='/register'>Try again</a>"
        conn.close()
        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if 'username' not in session:
        return redirect(url_for('login'))

    username = session['username']

    if request.method == 'POST':
        # If the clear button was clicked
        if 'clear' in request.form:
            conn = sqlite3.connect('chatbot.db')
            cursor = conn.cursor()
            cursor.execute("DELETE FROM interactions WHERE username = ?", (username,))
            conn.commit()
            conn.close()
            return render_template('chatbot.html', message="Chat history cleared.")

        # Handle normal message input
        user_input = request.form['message']
        response = get_response(user_input)
        vader_score, blob_score = analyze_sentiment(user_input)

        # Save interaction with sentiment and username
        save_interaction(user_input, response, vader_score, blob_score, feedback=None, username=username)

        return render_template('chatbot.html',
                               user_input=user_input,
                               response=response,
                               vader_score=vader_score,
                               blob_score=blob_score)

    return render_template('chatbot.html')


@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))


# --- Main ---
if __name__ == '__main__':
    app.run(debug=True)
