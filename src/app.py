#!/usr/bin/env python3
"""
Simple Python application for demonstration purposes.
Now imports configuration with secrets.
"""

import os
import sys
from config import get_database_url, get_api_key, DATABASE_CONFIG

def main():
    print("Demo application starting...")
    
    # Safe configuration
    debug_mode = os.getenv('DEBUG', 'false').lower() == 'true'
    port = int(os.getenv('PORT', 8080))
    
    print(f"Debug mode: {debug_mode}")
    print(f"Port: {port}")
    
    # Use configuration (with secrets)
    db_url = get_database_url()
    api_key = get_api_key('openai')
    
    print("Configuration loaded from config.py")
    print("Application ready!")

if __name__ == "__main__":
    main()
