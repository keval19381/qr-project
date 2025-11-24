import qrcode
import csv
import os
import json
import sys
from pathlib import Path

def generate_qr_codes(input_file, output_dir):
    """
    Generate QR codes from student data in CSV file
    
    Args:
        input_file (str): Path to the CSV file containing student data
        output_dir (str): Directory where QR codes will be saved
    """
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Read student data from CSV
    students = []
    try:
        with open(input_file, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                students.append(row)
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return False
    
    print(f"Generating QR codes for {len(students)} students...")
    
    # Generate QR code for each student
    for student in students:
        try:
            # Create QR data
            qr_data = json.dumps({
                "student_id": student.get("student_id", ""),
                "name": student.get("name", ""),
                "class": student.get("class", "")
            })
            
            # Generate QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(qr_data)
            qr.make(fit=True)
            
            # Create image
            img = qr.make_image(fill_color="black", back_color="white")
            
            # Save image
            file_name = f"{student['student_id']}.png"
            file_path = os.path.join(output_dir, file_name)
            img.save(file_path)
            
            print(f"Generated QR code for {student['name']} ({student['student_id']})")
        except Exception as e:
            print(f"Error generating QR code for {student.get('name', 'unknown')}: {e}")
    
    print(f"QR code generation completed. {len(students)} QR codes created in {output_dir}")
    return True

def create_sample_student_list(output_file):
    """
    Create a sample student list CSV file
    
    Args:
        output_file (str): Path to save the sample student list
    """
    # Sample student data
    students = [
        {"student_id": "SJC001", "name": "John Doe", "class": "BCA 1st Year"},
        {"student_id": "SJC002", "name": "Jane Smith", "class": "BCA 1st Year"},
        {"student_id": "SJC003", "name": "Robert Johnson", "class": "BCA 1st Year"},
        {"student_id": "SJC004", "name": "Emily Davis", "class": "BCA 1st Year"},
        {"student_id": "SJC005", "name": "Michael Brown", "class": "BCA 1st Year"},
        {"student_id": "SJC006", "name": "Sarah Wilson", "class": "BCA 1st Year"},
        {"student_id": "SJC007", "name": "David Lee", "class": "BCA 1st Year"},
        {"student_id": "SJC008", "name": "Jennifer Taylor", "class": "BCA 1st Year"},
        {"student_id": "SJC009", "name": "Matthew Anderson", "class": "BCA 1st Year"},
        {"student_id": "SJC010", "name": "Elizabeth Thomas", "class": "BCA 1st Year"}
    ]
    
    # Write student data to CSV
    try:
        with open(output_file, 'w', newline='') as csvfile:
            fieldnames = ['student_id', 'name', 'class']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for student in students:
                writer.writerow(student)
        
        print(f"Sample student list created at {output_file}")
        return True
    except Exception as e:
        print(f"Error creating sample student list: {e}")
        return False

if __name__ == "__main__":
    # Define paths
    current_dir = Path(__file__).parent
    student_list_file = current_dir / "student_list.csv"
    qr_codes_dir = current_dir / "qr_codes"
    
    # Create sample student list if it doesn't exist
    if not os.path.exists(student_list_file):
        create_sample_student_list(student_list_file)
    
    # Generate QR codes
    generate_qr_codes(student_list_file, qr_codes_dir) 