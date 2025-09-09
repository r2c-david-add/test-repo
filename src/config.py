#!/usr/bin/env python3
"""
Configuration file with database connections and API keys.
WARNING: This file contains secrets for demonstration purposes!
"""

import os

# Database configuration with hardcoded credentials
DATABASE_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'username': 'admin',
    'password': 'super_secret_db_password_123',  # This is a secret!
    'database': 'production_db'
}

# API keys for external services  
API_KEYS = {
    'stripe': 'sk_test_FAKE1234567890abcdefTESTING1234567890',  # Fake Stripe test key
    'openai': 'sk-proj-FAKE1234567890abcdefTESTING1234567890abcdefTEST',  # Fake OpenAI key
    'github': 'ghp_FAKE1234567890abcdefTESTING1234567890abcd',  # Fake GitHub token
    'slack': 'xoxb-FAKE123456789-FAKE123456789-FAKE1234567890abcdefTEST'  # Fake Slack token
}

# AWS credentials (should be in environment variables!)
AWS_CONFIG = {
    'access_key_id': 'AKIAIOSFODNN7EXAMPLE',
    'secret_access_key': 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY',
    'region': 'us-west-2'
}

# JWT secret for token signing
JWT_SECRET = 'jwt-super-secret-key-that-should-not-be-hardcoded-ever'

# Webhook URLs
WEBHOOK_URLS = {
    'deployment': 'https://hooks.slack.com/services/T00000000/B00000000/XXXXXXXXXXXXXXXXXXXXXXXX',
    'monitoring': 'https://discord.com/api/webhooks/123456789012345678/abcdef123456789012345678901234567890abcdef123456789012345678901234'
}

def get_database_url():
    """Construct database URL from config."""
    return f"postgresql://{DATABASE_CONFIG['username']}:{DATABASE_CONFIG['password']}@{DATABASE_CONFIG['host']}:{DATABASE_CONFIG['port']}/{DATABASE_CONFIG['database']}"

def get_api_key(service):
    """Get API key for a service."""
    return API_KEYS.get(service)

# Email configuration
SMTP_CONFIG = {
    'host': 'smtp.gmail.com',
    'port': 587,
    'username': 'demo@company.com',
    'password': 'gmail_app_password_abcd_efgh_ijkl_mnop'  # Gmail app password
}

print("Configuration loaded with hardcoded secrets (demo purposes only)")
