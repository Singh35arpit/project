#!/usr/bin/env python3
# =============================================================================
# Career Recommendation System - Application Entry Point
# =============================================================================
# BCA AI/ML Major Project
# File: run.py
# Description: Main entry point to run the Flask application
# Usage: python run.py
# =============================================================================

import os
import sys

# Add project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from app import create_app

# Create Flask application instance
app = create_app()

# Template filter for JSON parsing in templates
@app.template_filter('from_json')
def from_json(value):
    """
    Template filter to parse JSON strings.
    
    Usage in templates:
        {{ json_string|from_json }}
    
    Args:
        value (str): JSON string to parse
        
    Returns:
        dict/list: Parsed JSON object
    """
    import json
    return json.loads(value)


if __name__ == '__main__':
    # Run the Flask development server
    # For production, use a WSGI server like Gunicorn
    app.run(
        host='0.0.0.0',      # Listen on all available interfaces
        port=5000,           # Default Flask port
        debug=True           # Enable debug mode (disable in production)
    )
