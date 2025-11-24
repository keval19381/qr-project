import json
import os
import csv
from datetime import datetime, timedelta

def validate_qr_data(qr_data):
    """
    Validates QR data to ensure it contains required fields
    """
    try:
        data = json.loads(qr_data)
        required_fields = ['student_id', 'name', 'class']
        
        for field in required_fields:
            if field not in data:
                return False, f"Missing required field: {field}"
        
        return True, data
    except json.JSONDecodeError:
        return False, "Invalid QR data format. Expected JSON."
    except Exception as e:
        return False, str(e)

def get_attendance_status(time_str):
    """
    Determines attendance status based on the time
    """
    try:
        hour, minute = map(int, time_str.split(':'))
        
        if hour < 8 or (hour == 8 and minute == 0):
            return "On Time"
        elif hour == 8 and minute <= 15:
            return "Late"
        else:
            return "Very Late"
    except:
        return "Unknown"

def get_statistics(data_file, date=None):
    """
    Generates attendance statistics for a given date
    """
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    
    stats = {
        "date": date,
        "total": 0,
        "on_time": 0,
        "late": 0,
        "very_late": 0,
        "absent": 0,
        "percentage": 0
    }
    
    if not os.path.exists(data_file):
        return stats
    
    with open(data_file, 'r') as f:
        reader = csv.reader(f)
        next(reader, None)  # Skip header
        
        for row in reader:
            if len(row) >= 6 and row[3] == date:
                stats["total"] += 1
                
                if row[5] == "On Time":
                    stats["on_time"] += 1
                elif row[5] == "Late":
                    stats["late"] += 1
                elif row[5] == "Very Late":
                    stats["very_late"] += 1
    
    # Calculate attendance percentage (assuming total students is known)
    # This would need to be updated with actual class size
    total_students = 40  # Example class size
    stats["percentage"] = round((stats["total"] / total_students) * 100, 2) if total_students > 0 else 0
    stats["absent"] = total_students - stats["total"]
    
    return stats

def get_weekly_report(data_file):
    """
    Generates a weekly attendance report
    """
    today = datetime.now().date()
    start_of_week = today - timedelta(days=today.weekday())
    
    report = []
    for i in range(7):
        date = (start_of_week + timedelta(days=i)).strftime("%Y-%m-%d")
        stats = get_statistics(data_file, date)
        report.append(stats)
    
    return report

def export_to_csv(data, export_file):
    """
    Exports attendance data to a CSV file
    """
    directory = os.path.dirname(export_file)
    if not os.path.exists(directory):
        os.makedirs(directory)
    
    with open(export_file, 'w', newline='') as f:
        if not data:
            return False
        
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    
    return True 