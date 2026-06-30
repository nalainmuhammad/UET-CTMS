from re import search
from utils.json_handler import load_data, save_data, get_next_id

class StudentController:
    """Student controller"""
    
    def get_all_students(self):
        """Get all students"""
        return load_data('students')
    
    def get_student_by_id(self, student_id):
        """Get student by ID"""
        students = load_data('students')
        for student in students:
            if student['id'] == student_id:
                return student
        return None
    
    def get_student_by_user_id(self, user_id):
        """Get student by user ID"""
        students = load_data('students')
        for student in students:
            if student.get('user_id') == user_id:
                return student
        return None
    
    def add_student(self, user_id, name, roll_no, phone, address, route_id):
        """Add new student"""
        students = load_data('students')
        
        # Check if roll number already exists
        for student in students:
            if student['roll_no'] == roll_no:
                return False, 'Roll number already exists'
        
        new_student = {
            'id': get_next_id(students),
            'user_id': user_id,
            'name': name,
            'roll_no': roll_no,
            'phone': phone,
            'address': address,
            'route_id': route_id,
            'assigned_bus': None
        }
        
        students.append(new_student)
        save_data('students', students)
        
        return True, 'Student registered successfully!'
    
    def update_student(self, student_id, data):
        """Update student information"""
        students = load_data('students')
        
        for student in students:
            if student['id'] == student_id:
                student.update(data)
                save_data('students', students)
                return True, 'Student updated successfully!'
        
        return False, 'Student not found'
    
    def delete_student(self, student_id):
        """Delete student"""
        students = load_data('students')
        students = [s for s in students if s['id'] != student_id]
        save_data('students', students)
        
        return True, 'Student deleted successfully!'
    
    def get_unassigned_students(self):
        """Get students without assigned bus"""
        students = load_data('students')
        return [s for s in students if not s.get('assigned_bus')]
    
    def assign_bus(self, student_id, bus_id):
        """Assign bus to student"""
        students = load_data('students')
        
        for student in students:
            if student['id'] == student_id:
                student['assigned_bus'] = bus_id
                save_data('students', students)
                return True, 'Bus assigned successfully!'
        
        return False, 'Student not found'
    
    def get_filtered_students(self, search):
        """Return students filtered by name or roll_no"""
        students = self.get_all_students()
        search_lower = search.lower()
        filtered = [
            s for s in students 
            if search_lower in s['name'].lower() or search_lower in s['roll_no'].lower()
        ]
        return filtered