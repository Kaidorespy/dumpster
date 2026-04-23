"""
Dumpster - The satisfying phone-to-PC transfer app!
Inspired by the Grinch dumping stuff into the crumpit and hitting that BIG RED BUTTON.
"""

import os
import json
from datetime import datetime
from pathlib import Path
from flask import Flask, request, render_template, jsonify, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configuration
DEFAULT_DUMP_FOLDER = Path.home() / "Dumpster"
DUMP_FOLDER = Path(os.environ.get("DUMPSTER_FOLDER", DEFAULT_DUMP_FOLDER))

# Ensure dump folder exists
DUMP_FOLDER.mkdir(parents=True, exist_ok=True)

# Max file size: 100MB
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024


@app.route('/')
def index():
    """Serve the main Dumpster UI."""
    return render_template('index.html')


@app.route('/dump', methods=['POST'])
def dump():
    """
    Receive dumped content - text and/or files.
    Everything gets dumped into the crumpit!
    """
    dumped_items = []
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Handle text content
    text_content = request.form.get('text', '').strip()
    if text_content:
        text_filename = f"dump_{timestamp}.txt"
        text_path = DUMP_FOLDER / text_filename
        text_path.write_text(text_content, encoding='utf-8')
        dumped_items.append({
            'type': 'text',
            'name': text_filename,
            'size': len(text_content)
        })

    # Handle files
    files = request.files.getlist('files')
    for file in files:
        if file and file.filename:
            # Secure the filename and add timestamp to avoid overwrites
            original_name = secure_filename(file.filename)
            if original_name:
                name_parts = original_name.rsplit('.', 1)
                if len(name_parts) > 1:
                    new_filename = f"{name_parts[0]}_{timestamp}.{name_parts[1]}"
                else:
                    new_filename = f"{original_name}_{timestamp}"

                file_path = DUMP_FOLDER / new_filename
                file.save(str(file_path))
                dumped_items.append({
                    'type': 'file',
                    'name': new_filename,
                    'original_name': original_name,
                    'size': file_path.stat().st_size
                })

    if dumped_items:
        return jsonify({
            'success': True,
            'message': 'DUMPED!',
            'items': dumped_items,
            'dump_folder': str(DUMP_FOLDER)
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Nothing to dump! Add some text or files first.'
        }), 400


@app.route('/status')
def status():
    """Health check and config info."""
    return jsonify({
        'status': 'ready',
        'dump_folder': str(DUMP_FOLDER),
        'folder_exists': DUMP_FOLDER.exists()
    })


def get_local_ip():
    """Get the local IP address for display."""
    import socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"


if __name__ == '__main__':
    port = int(os.environ.get("DUMPSTER_PORT", 5050))

    print(r"""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║   ██████╗ ██╗   ██╗███╗   ███╗██████╗ ███████╗████████╗      ║
    ║   ██╔══██╗██║   ██║████╗ ████║██╔══██╗██╔════╝╚══██╔══╝      ║
    ║   ██║  ██║██║   ██║██╔████╔██║██████╔╝███████╗   ██║         ║
    ║   ██║  ██║██║   ██║██║╚██╔╝██║██╔═══╝ ╚════██║   ██║         ║
    ║   ██████╔╝╚██████╔╝██║ ╚═╝ ██║██║     ███████║   ██║         ║
    ║   ╚═════╝  ╚═════╝ ╚═╝     ╚═╝╚═╝     ╚══════╝   ╚═╝         ║
    ║                                                               ║
    ║   🗑️  Phone-to-PC Transfer - Hit the BIG RED BUTTON! 🔴      ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)

    local_ip = get_local_ip()
    print(f"  📂 Dumping to: {DUMP_FOLDER}")
    print(f"  🌐 Local access: http://localhost:{port}")
    print(f"  📱 Phone access: http://{local_ip}:{port}")
    print(f"\n  Point your phone browser to the address above!")
    print(f"  (Make sure you're on the same WiFi network)\n")

    app.run(host='0.0.0.0', port=port, debug=True)
