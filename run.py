import subprocess
import sys
import os

# Ensure the streamlit config directory exists
os.makedirs('.streamlit', exist_ok=True)

# Write the config file
with open('.streamlit/config.toml', 'w') as f:
    f.write("""
[server]
headless = true
address = "0.0.0.0"
port = 5000
enableCORS = false
enableXsrfProtection = false
    """)

# Run the streamlit app
cmd = [sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "5000"]
subprocess.run(cmd)