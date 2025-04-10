#!/usr/bin/env python3

import streamlit.web.cli as stcli
import sys
import os

# Make sure the streamlit directory exists
os.makedirs('.streamlit', exist_ok=True)

# Create the config file
with open('.streamlit/config.toml', 'w') as f:
    f.write("""
[server]
headless = true
enableCORS = false
enableXsrfProtection = false

[browser]
gatherUsageStats = false
serverAddress = "localhost"
    """)

# Run the application
if __name__ == "__main__":
    sys.argv = ["streamlit", "run", "simple_app.py", "--server.port=5000", "--server.address=localhost"]
    sys.exit(stcli.main())
