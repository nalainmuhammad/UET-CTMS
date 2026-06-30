from utils.json_handler import load_data, save_data, get_next_id
from datetime import datetime

class AttendanceModel:
    """Attendance model for attendance tracking"""
    
    @staticmethod
    def mark_student_attendance(student_id, date, status):
        """Mark student attendance"""
        attendance_records = load_data('attendance')
        
        # Check if already marked for this date
        for record in attendance_records:
            if (record.get('student_id') == student_id and 
                record.get('date') == date and 
                record.get('type') == 'student'):
                record['status'] = status
                save_data('attendance', attendance_records)
                return record
        
        # Create new record
        new_record = {
            'id': get_next_id(attendance_records),
            'type': 'student',
            'student_id': student_id,
            'date': date,
            'status': status
        }
        
        attendance_records.append(new_record)
        save_data('attendance', attendance_records)
        return new_record
    
    @staticmethod
    def mark_driver_attendance(driver_id, date, status):
        """Mark driver attendance"""
        attendance_records = load_data('attendance')
        
        # Check if already marked for this date
        for record in attendance_records:
            if (record.get('driver_id') == driver_id and 
                record.get('date') == date and 
                record.get('type') == 'driver'):
                record['status'] = status
                save_data('attendance', attendance_records)
                return record
        
        # Create new record
        new_record = {
            'id': get_next_id(attendance_records),
            'type': 'driver',
            'driver_id': driver_id,
            'date': date,
            'status': status
        }
        
        attendance_records.append(new_record)
        save_data('attendance', attendance_records)
        return new_record
    
    @staticmethod
    def get_student_attendance(student_id):
        """Get all attendance records for a student"""
        attendance_records = load_data('attendance')
        return [r for r in attendance_records 
                if r.get('student_id') == student_id and r.get('type') == 'student']
    
    @staticmethod
    def get_driver_attendance(driver_id):
        """Get all attendance records for a driver"""
        attendance_records = load_data('attendance')
        return [r for r in attendance_records 
                if r.get('driver_id') == driver_id and r.get('type') == 'driver']
    
    @staticmethod
    def get_attendance_by_date(date, attendance_type='student'):
        """Get attendance records for a specific date"""
        attendance_records = load_data('attendance')
        return [r for r in attendance_records 
                if r.get('date') == date and r.get('type') == attendance_type]
    
    @staticmethod
    def calculate_stats(records):
        """Calculate attendance statistics"""
        total = len(records)
        if total == 0:
            return {
                'total': 0,
                'present': 0,
                'absent': 0,
                'leave': 0,
                'percentage': 0
            }
        
        present = sum(1 for r in records if r['status'] == 'present')
        absent = sum(1 for r in records if r['status'] == 'absent')
        leave = sum(1 for r in records if r['status'] == 'leave')
        percentage = (present / total * 100) if total > 0 else 0
        
        return {
            'total': total,
            'present': present,
            'absent': absent,
            'leave': leave,
            'percentage': round(percentage, 2)
        }
    
    @staticmethod
    def get_all_attendance():
        """Get all attendance records"""
        return load_data('attendance')