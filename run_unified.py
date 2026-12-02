import subprocess
import time
import sys
import os

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def main():
    print("=" * 65)
    print("🚀 Launching PersonaFlow AI Connected Platform")
    print("   [Frontend Studio + FastAPI Backend + Streamlit Dashboard]")
    print("=" * 65)
    
    # 1. Start FastAPI Backend on Port 5000
    print("[1/3] Starting FastAPI Backend on http://localhost:5000...")
    backend_process = subprocess.Popen([sys.executable, "server.py"])
    
    # 2. Start Frontend Web Studio on Port 3000
    print("[2/3] Starting Frontend Web Studio on http://localhost:3000...")
    frontend_process = subprocess.Popen([sys.executable, "-m", "http.server", "3000"])
    
    # 3. Start Streamlit Dashboard on Port 8501
    print("[3/3] Starting Streamlit Dashboard on http://localhost:8501...")
    streamlit_process = subprocess.Popen([
        sys.executable, "-m", "streamlit", "run", "app.py", 
        "--server.port", "8501", 
        "--server.headless", "true"
    ])
    
    time.sleep(2.5)
    print("\n" + "=" * 65)
    print("✅ All services are connected and live!")
    print("👉 FastAPI Backend API:      http://localhost:5000/docs (Interactive Swagger)")
    print("👉 Frontend Creative Studio: http://localhost:3000")
    print("👉 Unified Streamlit App:    http://localhost:8501")
    print("=" * 65 + "\n")
    print("Press Ctrl+C to shut down all servers.")
    
    try:
        backend_process.wait()
        frontend_process.wait()
        streamlit_process.wait()
    except KeyboardInterrupt:
        print("\nShutting down PersonaFlow servers...")
        backend_process.terminate()
        frontend_process.terminate()
        streamlit_process.terminate()

if __name__ == "__main__":
    main()
