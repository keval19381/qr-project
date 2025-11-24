from flask import Flask, request, jsonify, send_from_directory, render_template
from flask_cors import CORS
from datetime import datetime, timedelta
import json, csv, os, sys
import pandas as pd
import sqlite3

# For Vercel serverless function
serverless_wsgi = None
ON_VERCEL = os.environ.get('VERCEL')
ON_RENDER = os.environ.get('RENDER') or os.environ.get('IS_RENDER')

if ON_VERCEL:
    try:
        import serverless_wsgi
    except ImportError:
        pass

app = Flask(__name__)
CORS(app)

# Define paths for data storage
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
ATTENDANCE_CSV = os.path.join(DATA_DIR, 'attendance.csv')
STUDENTS_CSV = os.path.join(DATA_DIR, 'students.csv')

# For Vercel/Render compatibility
# Determine if we're running on Vercel or Render
if ON_VERCEL:
    # Use /tmp directory for database on Vercel
    DATABASE_PATH = os.path.join('/tmp', 'attendance.db')
elif ON_RENDER:
    # Use /tmp directory for database on Render
    DATABASE_PATH = os.path.join('/tmp', 'attendance.db')
else:
    # Use data directory for local development
    DATABASE_PATH = os.path.join(DATA_DIR, 'attendance.db')

# Create data directory if it doesn't exist
os.makedirs(DATA_DIR, exist_ok=True)

# Rest of the file remains unchanged... 