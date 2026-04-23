"""
ngrok tunnel for Dumpster - access from anywhere!

This script starts an ngrok tunnel to your local Dumpster instance,
allowing you to dump files from your phone even when not on the same WiFi.

Requirements:
    pip install pyngrok

Usage:
    python ngrok_sync.py

The script will print a public URL you can access from any device.
"""

import subprocess
import sys
import time
import os


def check_pyngrok():
    """Check if pyngrok is installed, install if not."""
    try:
        from pyngrok import ngrok
        return True
    except ImportError:
        print("pyngrok not installed. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyngrok"])
        return True


def main():
    check_pyngrok()
    from pyngrok import ngrok, conf

    port = int(os.environ.get("DUMPSTER_PORT", 5050))

    print(r"""
    ╔═══════════════════════════════════════════════════════════════╗
    ║   DUMPSTER + NGROK                                            ║
    ║   Access your dumpster from anywhere!                         ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)

    # Start ngrok tunnel
    print(f"Starting ngrok tunnel to port {port}...")
    public_url = ngrok.connect(port, "http")

    print(f"""
    ╔═══════════════════════════════════════════════════════════════╗
    ║   TUNNEL ACTIVE!                                              ║
    ╠═══════════════════════════════════════════════════════════════╣
    ║                                                               ║
    ║   Public URL: {str(public_url.public_url):<45} ║
    ║                                                               ║
    ║   Open this URL on your phone to dump files!                  ║
    ║                                                               ║
    ║   Press Ctrl+C to stop the tunnel.                            ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)

    print("NOTE: Make sure app.py is running in another terminal!")
    print()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down ngrok tunnel...")
        ngrok.disconnect(public_url.public_url)
        ngrok.kill()
        print("Tunnel closed.")


if __name__ == "__main__":
    main()
