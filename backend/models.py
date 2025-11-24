import csv
import os
from datetime import datetime

class Student:
    def __init__(self, student_id, name, class_name):
        self.student_id = student_id
        self.name = name
        self.class_name = class_name
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            student_id=data.get('student_id', ''),
            name=data.get('name', ''),
            class_name=data.get('class', '')
        )
    
    def to_dict(self):
        return {
            'student_id': self.student_id,
            'name': self.name,
            'class': self.class_name
        }

class AttendanceRecord:
    def __init__(self, student_id, name, class_name, date, time, status):
        self.student_id = student_id
        self.name = name
        self.class_name = class_name
        self.date = date
        self.time = time
        self.status = status
    
    @classmethod
    def from_row(cls, row):
        if len(row) >= 6:
            return cls(
                student_id=row[0],
                name=row[1],
                class_name=row[2],
                date=row[3],
                time=row[4],
                status=row[5]
            )
        return None
    
    def to_dict(self):
        return {
            'student_id': self.student_id,
            'name': self.name,
            'class': self.class_name,
            'date': self.date,
            'time': self.time,
            'status': self.status
        }

class AttendanceManager:
    def __init__(self, data_file):
        self.data_file = data_file
        
        # Ensure data file exists with headers
        if not os.path.exists(data_file):
            directory = os.path.dirname(data_file)
            if not os.path.exists(directory):
                os.makedirs(directory)
            
            with open(data_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['student_id', 'name', 'class', 'date', 'time', 'status'])
    
    def mark_attendance(self, student, status=None):
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        current_date = now.strftime("%Y-%m-%d")
        
        # Calculate status if not provided
        if status is None:
            hour, minute = map(int, current_time.split(":"))
            if hour < 8 or (hour == 8 and minute == 0):
                status = "On Time"
            elif hour == 8 and minute <= 15:
                status = "Late"
            else:
                status = "Very Late"
        
        # Check if already marked
        if self.is_already_marked(student.student_id, current_date):
            return False, "Already marked attendance today"
        
        # Add record
        with open(self.data_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                student.student_id,
                student.name,
                student.class_name,
                current_date,
                current_time,
                status
            ])
        
        return True, f"Attendance marked as {status}"
    
    def is_already_marked(self, student_id, date):
        if not os.path.exists(self.data_file):
            return False
        
        with open(self.data_file, 'r') as f:
            reader = csv.reader(f)
            next(reader, None)  # Skip header
            for row in reader:
                if len(row) >= 4 and row[0] == student_id and row[3] == date:
                    return True
        
        return False
    
    def get_daily_records(self, date=None):
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        records = []
        if not os.path.exists(self.data_file):
            return records
        
        with open(self.data_file, 'r') as f:
            reader = csv.reader(f)
            next(reader, None)  # Skip header
            for row in reader:
                if len(row) >= 4 and row[3] == date:
                    record = AttendanceRecord.from_row(row)
                    if record:
                        records.append(record.to_dict())
        
        return records 