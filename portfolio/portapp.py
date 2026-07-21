import sys
import subprocess
import threading
from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

active_process = {"process": None}


def stream_stdout(process):
    """Reads terminal output line-by-line and streams it to the browser."""
    while True:
        line = process.stdout.readline()
        if not line and process.poll() is not None:
            break
        if line:
            socketio.emit('terminal_output', {'data': line})

    exit_code = process.poll()
    socketio.emit('terminal_output', {'data': f"\n[Process finished with exit code {exit_code}]\n"})
    active_process["process"] = None


@app.route('/')
def home():
    return render_template('index.html')


@socketio.on('start_project')
def handle_start_project(data):
    script_name = data.get('script')

    if active_process["process"] is not None:
        active_process["process"].kill()
        active_process["process"] = None

    socketio.emit('terminal_output', {'data': f"$ python3 {script_name}\n"})

    try:
        process = subprocess.Popen(
            [sys.executable, "-u", script_name],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )
        active_process["process"] = process

        thread = threading.Thread(target=stream_stdout, args=(process,), daemon=True)
        thread.start()

    except Exception as e:
        socketio.emit('terminal_output', {'data': f"Error starting script: {str(e)}\n"})


@socketio.on('terminal_input')
def handle_terminal_input(data):
    user_input = data.get('input', '')
    process = active_process["process"]

    if process and process.poll() is None:
        try:
            process.stdin.write(user_input + "\n")
            process.stdin.flush()
        except Exception as e:
            socketio.emit('terminal_output', {'data': f"\nError sending input: {str(e)}\n"})


@socketio.on('kill_project')
def handle_kill_project():
    if active_process["process"] is not None:
        active_process["process"].kill()
        active_process["process"] = None
        socketio.emit('terminal_output', {'data': "\n[Process stopped by user]\n"})


if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)