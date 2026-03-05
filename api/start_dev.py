import os
import sys
import time
from pyngrok import ngrok
import uvicorn
from multiprocessing import Process
import socket

def start_ngrok():
    port = 8000
    # Open a ngrok tunnel to the dev server
    public_url = ngrok.connect(port).public_url
    print("\n" + "="*60)
    print(f"✅ NGROK TUNNEL IS LIVE!")
    print(f"✅ Copy this into GitHub 'Webhook URL':\n   {public_url}/api/webhooks/github")
    print(f"✅ Your Webhook Secret is: super_secret_docpulse_123")
    print("="*60 + "\n")
    # Keep the process alive so the tunnel stays open
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Closing ngrok tunnel...")

if __name__ == "__main__":
    print("Starting FastAPI and Ngrok...")
    
    # Start ngrok in a separate process
    ngrok_process = Process(target=start_ngrok)
    ngrok_process.start()
    
    # Start uvicorn in the main process
    try:
        import sys
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        from dotenv import load_dotenv
        load_dotenv()
        uvicorn.run("api.main:app", host="127.0.0.1", port=8000, reload=True)
    except KeyboardInterrupt:
        pass
    finally:
        ngrok_process.terminate()
