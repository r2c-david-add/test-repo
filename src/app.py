#!/usr/bin/env python3
"""
Simple Python application for demonstration purposes.
This is the initial version without any secrets.
"""

import os
import sys

def main():
    print("Demo application starting...")
    
    # Safe configuration
    debug_mode = os.getenv('DEBUG', 'false').lower() == 'true'
    port = int(os.getenv('PORT', 8080))
    
    print(f"Debug mode: {debug_mode}")
    print(f"Port: {port}")
    print("Application ready!")

if __name__ == "__main__":
    main()
