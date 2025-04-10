import subprocess
import sys
import os
import signal

# Ensure the streamlit config directory exists
os.makedirs('.streamlit', exist_ok=True)

# Write the config file with the most permissive settings
with open('.streamlit/config.toml', 'w') as f:
    f.write("""
[server]
headless = true
address = "0.0.0.0"
port = 5000
enableCORS = false
enableXsrfProtection = false
runOnSave = true
maxUploadSize = 200
maxMessageSize = 200

[browser]
gatherUsageStats = false
serverAddress = "0.0.0.0"
serverPort = 5000
    """)

# Better way to handle Streamlit process
def run_streamlit():
    print("Starting Streamlit server on http://0.0.0.0:5000")
    cmd = [sys.executable, "-m", "streamlit", "run", "simple_app.py", 
           "--server.port=5000", 
           "--server.address=0.0.0.0",
           "--server.enableCORS=false",
           "--server.enableXsrfProtection=false"]
    
    process = None
    try:
        process = subprocess.Popen(cmd)
        # Wait for the process to complete
        process.wait()
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        if process:
            process.send_signal(signal.SIGINT)
        print("Streamlit server stopped")
    except Exception as e:
        print(f"Error running Streamlit: {e}")
    finally:
        if process and process.poll() is None:
            process.terminate()

if __name__ == "__main__":
    run_streamlit()