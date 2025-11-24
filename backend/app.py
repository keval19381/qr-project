from flask import Flask, request, jsonify, send_from_directory, render_template, send_file
from flask_cors import CORS
from datetime import datetime, timedelta
import json, csv, os, sys, io
import pandas as pd
import sqlite3
import psycopg2
import psycopg2.extras

# Try to import Turso client
try:
    from libsql_client import SyncClient
    TURSO_AVAILABLE = True
except ImportError:
    TURSO_AVAILABLE = False

# Define paths for data storage (move this up)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
ATTENDANCE_CSV = os.path.join(DATA_DIR, 'attendance.csv')
STUDENTS_CSV = os.path.join(DATA_DIR, 'students.csv')

# For Vercel/Render serverless function
serverless_wsgi = None
ON_VERCEL = os.environ.get('VERCEL')
ON_RENDER = os.environ.get('RENDER')
if ON_RENDER:
    # Use /tmp directory on Render (writable)
    DATABASE_PATH = '/tmp/attendance.db'
elif ON_VERCEL:
    # Vercel does not support persistent storage; use an external DB instead
    DATABASE_PATH = os.environ.get('EXTERNAL_DB_PATH', '/tmp/attendance.db')
else:
    # Use data directory for local development
    DATABASE_PATH = os.path.join(DATA_DIR, 'attendance.db')

app = Flask(__name__, static_folder=None)
CORS(app)

# Create data directory if it doesn't exist
os.makedirs(DATA_DIR, exist_ok=True)

# --- DATABASE CONNECTION LOGIC ---
class DBConn:
    def __init__(self, conn, is_postgres):
        self.conn = conn
        self.is_postgres = is_postgres

def get_db_connection():
    # Check for Supabase database URL first
    db_url = os.environ.get('SUPABASE_DB_URL')
    if db_url:
        print("[INFO] Using external PostgreSQL:", db_url)
        conn = psycopg2.connect(db_url, cursor_factory=psycopg2.extras.RealDictCursor)
        return DBConn(conn, True)
    else:
        print("[INFO] Using local SQLite:", DATABASE_PATH)
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        return DBConn(conn, False)

def get_placeholder(conn):
    return '%s' if conn.is_postgres else '?'

# Create data directory if not exists
os.makedirs(DATA_DIR, exist_ok=True)

# Create database and table if not exists
def init_db():
    # For Supabase/PostgreSQL, we'll create tables on first connection
    # Local SQLite initialization
    if not os.environ.get('SUPABASE_DB_URL'):
        # Ensure the directory exists for the database
        db_dir = os.path.dirname(DATABASE_PATH)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir, exist_ok=True)
        
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            name TEXT NOT NULL,
            class TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )
        ''')
        # Insert default settings if they don't exist
        cursor.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", ('on_time_hour', '8'))
        cursor.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", ('on_time_minute', '0'))
        cursor.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", ('late_threshold_minutes', '15'))
        conn.commit()
        conn.close()

# Initialize database
init_db()

# Migrate existing CSV data to SQLite if needed
def migrate_csv_to_db():
    if os.path.exists(ATTENDANCE_CSV) and os.path.getsize(ATTENDANCE_CSV) > 0:
        try:
            # Read CSV file
            df = pd.read_csv(ATTENDANCE_CSV)
            
            # Ensure the directory exists for the database
            db_dir = os.path.dirname(DATABASE_PATH)
            if db_dir and not os.path.exists(db_dir):
                os.makedirs(db_dir, exist_ok=True)
            
            # Connect to SQLite
            conn = sqlite3.connect(DATABASE_PATH)
            
            # Check if we already migrated (to avoid duplicates)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM attendance")
            count = cursor.fetchone()[0]
            
            if count == 0:  # Only migrate if database is empty
                # Insert data into SQLite
                df.to_sql('attendance', conn, if_exists='append', index=False)
                print(f"Migrated {len(df)} records from CSV to SQLite database")
            
            conn.close()
        except Exception as e:
            print(f"Migration error: {str(e)}")

# Migrate existing data
migrate_csv_to_db()

# Ensure tables exist in Turso on startup
try:
    conn = get_db_connection()
    cursor = conn.conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT NOT NULL,
        name TEXT NOT NULL,
        class TEXT NOT NULL,
        date TEXT NOT NULL,
        time TEXT NOT NULL,
        status TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
    )''')
    if hasattr(conn.conn, 'commit'):
        conn.conn.commit()
    if hasattr(conn.conn, 'close'):
        conn.conn.close()
except Exception as e:
    print("[ERROR] Could not create tables:", e)

@app.route('/api/mark-attendance', methods=['POST'])
def mark():
    try:
        data = request.json
        qr_data = data.get('qrData', '')
        
        # Parse the QR data which is in JSON format
        student = json.loads(qr_data)

        now = datetime.now()
        current_time = now.strftime("%H:%M")
        current_date = now.strftime("%Y-%m-%d")

        print(f"[DEBUG] Marking attendance for: {student['student_id']} - {student['name']} - {student['class']} on {current_date}")

        # Get time settings from DB
        conn = get_db_connection()
        cursor = conn.conn.cursor()
        cursor.execute("SELECT key, value FROM settings")
        settings_rows = cursor.fetchall()
        settings = {row['key']: row['value'] for row in settings_rows}
        
        on_time_hour = int(settings.get('on_time_hour', 8))
        on_time_minute = int(settings.get('on_time_minute', 0))
        late_threshold = int(settings.get('late_threshold_minutes', 15))

        # Determine status based on configurable time
        class_start_time = now.replace(hour=on_time_hour, minute=on_time_minute, second=0, microsecond=0)
        late_time = class_start_time + timedelta(minutes=late_threshold)

        if now <= class_start_time:
            status = "On Time"
        elif now <= late_time:
            status = "Late"
        else:
            status = "Very Late"

        # Check if attendance already marked for this student_id, name, class, and date
        cursor.execute(f"SELECT * FROM attendance WHERE student_id = {get_placeholder(conn)} AND name = {get_placeholder(conn)} AND class = {get_placeholder(conn)} AND date = {get_placeholder(conn)}", (student['student_id'], student['name'], student['class'], current_date))
        existing_record = cursor.fetchone()
        
        if existing_record:
            print(f"[DEBUG] Found existing record: {existing_record}")
            conn.conn.close()
            return jsonify({
                "success": True,
                "message": "Already marked attendance today",
                "student": student,
                "status": "Already Marked",
                "time": current_time
            }), 200
        
        print(f"[DEBUG] No existing record found, inserting new attendance")
        
        # Otherwise, insert new record (even if same student_id, as long as name/class is different)
        cursor.execute(
            f"INSERT INTO attendance (student_id, name, class, date, time, status) VALUES ({get_placeholder(conn)}, {get_placeholder(conn)}, {get_placeholder(conn)}, {get_placeholder(conn)}, {get_placeholder(conn)}, {get_placeholder(conn)})",
            (student['student_id'], student['name'], student['class'], current_date, current_time, status)
        )
        conn.conn.commit()
        conn.conn.close()
        
        print(f"[DEBUG] Successfully inserted attendance record")
        
        # Also save to CSV for backward compatibility
        with open(ATTENDANCE_CSV, 'a', newline='') as f:
            writer = csv.writer(f)
            if os.path.getsize(ATTENDANCE_CSV) == 0:
                writer.writerow(['student_id', 'name', 'class', 'date', 'time', 'status'])
            writer.writerow([
                student['student_id'], 
                student['name'], 
                student['class'], 
                current_date, 
                current_time, 
                status
            ])
            
        return jsonify({
            "success": True,
            "message": f"Attendance marked as {status}",
            "student": student,
            "status": status,
            "time": current_time
        }), 200
    except Exception as e:
        print(f"[ERROR] Exception in mark attendance: {str(e)}")
        return jsonify({"success": False, "message": str(e)}), 500

@app.route('/api/get-attendance', methods=['GET'])
def get_attendance():
    try:
        date = request.args.get('date', datetime.now().strftime("%Y-%m-%d"))
        
        conn = get_db_connection()
        cursor = conn.conn.cursor()
        
        cursor.execute("SELECT * FROM attendance WHERE date = %s ORDER BY time", (date,))
        rows = cursor.fetchall()
        
        # Convert to list of dictionaries
        attendance_data = [dict(row) for row in rows]
        conn.conn.close()
        
        return jsonify({
            "success": True,
            "data": attendance_data
        }), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@app.route('/api/attendance-stats', methods=['GET'])
def attendance_stats():
    try:
        # Get stats for last 30 days
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        
        conn = get_db_connection()
        cursor = conn.conn.cursor()
        
        # Get daily attendance counts
        cursor.execute("""
            SELECT date, COUNT(*) as count, 
                   SUM(CASE WHEN status = 'On Time' THEN 1 ELSE 0 END) as on_time,
                   SUM(CASE WHEN status = 'Late' THEN 1 ELSE 0 END) as late,
                   SUM(CASE WHEN status = 'Very Late' THEN 1 ELSE 0 END) as very_late
            FROM attendance 
            WHERE date BETWEEN %s AND %s
            GROUP BY date
            ORDER BY date
        """, (start_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d")))
        
        daily_stats = [dict(row) for row in cursor.fetchall()]
        
        # Get class-wise attendance
        cursor.execute("""
            SELECT class, COUNT(DISTINCT student_id) as student_count,
                   COUNT(*) as attendance_count
            FROM attendance
            WHERE date BETWEEN %s AND %s
            GROUP BY class
        """, (start_date.strftime("%Y-%m-%d"), end_date.strftime("%Y-%m-%d")))
        
        class_stats = [dict(row) for row in cursor.fetchall()]
        
        conn.conn.close()
        
        return jsonify({
            "success": True,
            "daily_stats": daily_stats,
            "class_stats": class_stats
        }), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@app.route('/api/camera-permission-check', methods=['GET'])
def camera_permission_check():
    """
    An endpoint to handle camera permission check.
    
    This endpoint doesn't actually check camera permissions (which is client-side),
    but provides a standard response for the frontend to handle permissions gracefully.
    """
    return jsonify({
        "success": True,
        "message": "Camera permission check handler",
        "instructions": {
            "chrome": "Click the camera icon in the address bar and select 'Allow'",
            "firefox": "Click the camera icon in the address bar and select 'Allow'",
            "safari": "Go to Safari > Preferences > Websites > Camera and allow for this site",
            "edge": "Click the camera icon in the address bar and select 'Allow'",
            "mobile": "When prompted, tap 'Allow' to give camera access"
        }
    }), 200

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    # First, try to serve from the built frontend path
    frontend_path = os.path.join(os.path.dirname(BASE_DIR), 'frontend', 'build')
    
    # Check if the file exists in the frontend/build directory
    if path and os.path.exists(os.path.join(frontend_path, path)):
        return send_from_directory(frontend_path, path)
    
    # If not found, check if it's a known route
    if path in ['', 'index.html', 'dashboard', 'scanner', 'qr-generator', 'improved-qr-generator']:
        # For known routes, return the corresponding HTML file
        if path == '' or path == 'index.html':
            return send_from_directory(frontend_path, 'index.html')
        else:
            return send_from_directory(frontend_path, f"{path}.html")
    
    # Default to index.html for other paths
    return send_from_directory(frontend_path, 'index.html')

@app.route('/')
def index():
    """Serve the main index page"""
    frontend_path = os.path.join(os.path.dirname(BASE_DIR), 'frontend', 'build')
    return send_from_directory(frontend_path, 'index.html')

@app.route('/qr-generator')
def qr_generator():
    """Serve the QR generator page"""
    frontend_path = os.path.join(os.path.dirname(BASE_DIR), 'frontend', 'build')
    return send_from_directory(frontend_path, 'qr-generator.html')

@app.route('/improved-qr-generator', methods=['GET'])
def improved_qr_generator():
    """Serve the improved QR generator HTML page"""
    frontend_path = os.path.join(os.path.dirname(BASE_DIR), 'frontend', 'build')
    return send_from_directory(frontend_path, 'improved-qr-generator.html')

@app.route('/scanner', methods=['GET'])
def scanner():
    """Serve the scanner page"""
    frontend_path = os.path.join(os.path.dirname(BASE_DIR), 'frontend', 'build')
    return send_from_directory(frontend_path, 'scanner.html')

@app.route('/dashboard', methods=['GET'])
def dashboard():
    """Serve the dashboard page"""
    frontend_path = os.path.join(os.path.dirname(BASE_DIR), 'frontend', 'build')
    return send_from_directory(frontend_path, 'dashboard.html')

@app.route('/api/server-status', methods=['GET'])
def server_status():
    """Check server status"""
    return jsonify({
        "success": True,
        "status": "running",
        "version": "1.0.0",
        "uptime": "Active",
        "environment": "Development"
    }), 200

@app.route('/api/settings', methods=['GET', 'POST'])
def manage_settings():
    conn = get_db_connection()
    if request.method == 'POST':
        try:
            settings_data = request.json
            cursor = conn.conn.cursor()
            with conn.conn:
                for key, value in settings_data.items():
                    cursor.execute(
                        f"UPDATE settings SET value = {get_placeholder(conn)} WHERE key = {get_placeholder(conn)}",
                        (str(value), key)
                    )
            return jsonify({"success": True, "message": "Settings updated successfully"}), 200
        except Exception as e:
            return jsonify({"success": False, "message": str(e)}), 500
    else: # GET request
        try:
            cursor = conn.conn.cursor()
            cursor.execute("SELECT key, value FROM settings")
            settings_rows = cursor.fetchall()
            settings = {row['key']: row['value'] for row in settings_rows}
            return jsonify({"success": True, "settings": settings}), 200
        except Exception as e:
            return jsonify({"success": False, "message": str(e)}), 500

@app.route('/api/search-attendance', methods=['GET'])
def search_attendance():
    try:
        query = request.args.get('query', '').strip()
        if not query:
            return jsonify({"success": False, "message": "Search query cannot be empty."}), 400

        conn = get_db_connection()
        cursor = conn.conn.cursor()

        # Search by student_id or name
        search_query = f"%{query}%"
        cursor.execute(
            f"SELECT * FROM attendance WHERE student_id LIKE {get_placeholder(conn)} OR name LIKE {get_placeholder(conn)} ORDER BY date DESC, time DESC",
            (search_query, search_query)
        )
        
        rows = cursor.fetchall()
        search_results = [dict(row) for row in rows]
        conn.conn.close()

        return jsonify({
            "success": True,
            "data": search_results
        }), 200

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@app.route('/api/download-attendance', methods=['GET'])
def download_attendance():
    try:
        report_type = request.args.get('type', 'today')
        query = request.args.get('query', None)

        conn = get_db_connection()
        
        sql = "SELECT * FROM attendance"
        params = []
        where_clauses = []

        end_date = datetime.now()
        if report_type == 'today':
            where_clauses.append("date = %s")
            params.append(end_date.strftime("%Y-%m-%d"))
        elif report_type == 'last7days':
            start_date = (end_date - timedelta(days=7)).strftime("%Y-%m-%d")
            where_clauses.append("date BETWEEN %s AND %s")
            params.extend([start_date, end_date.strftime("%Y-%m-%d")])
        elif report_type == 'last30days':
            start_date = (end_date - timedelta(days=30)).strftime("%Y-%m-%d")
            where_clauses.append("date BETWEEN %s AND %s")
            params.extend([start_date, end_date.strftime("%Y-%m-%d")])
        
        if query:
            where_clauses.append("(student_id LIKE %s OR name LIKE %s)")
            params.extend([f"%{query}%", f"%{query}%"])

        if where_clauses:
            sql += " WHERE " + " AND ".join(where_clauses)
        
        sql += " ORDER BY date DESC, time DESC"
        
        cursor = conn.conn.cursor()
        cursor.execute(sql, tuple(params))
        records = cursor.fetchall()
        conn.conn.close()

        output = io.StringIO()
        writer = csv.writer(output)
        
        writer.writerow(['ID', 'Student ID', 'Name', 'Class', 'Date', 'Time', 'Status', 'Timestamp'])
        
        for record in records:
            writer.writerow(record)
        
        output.seek(0)
        
        filename = f'attendance_report_{report_type}'
        if query:
            filename += f'_{query}'
        filename += '.csv'

        return send_file(
            io.BytesIO(output.getvalue().encode()),
            mimetype='text/csv',
            as_attachment=True,
            download_name=filename
        )

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

# Run the app
if __name__ == '__main__':
    migrate_csv_to_db()
    print("Starting Flask server. API available at http://localhost:5000/")
    print("Access the application directly at http://localhost:5000/")
    app.run(debug=True)

# Handler for Vercel serverless functions
def handler(event, context):
    if ON_VERCEL and serverless_wsgi is not None:
        return serverless_wsgi.handle_request(app, event, context)
    return app 