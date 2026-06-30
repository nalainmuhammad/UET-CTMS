from utils.json_handler import load_data, save_data, get_next_id

class StudentModel:
    """Student model for student data management"""
    
    @staticmethod
    def create_student(user_id, name, roll_no, phone, address, route_id):
        """Create a new student"""
        students = load_data('students')
        
        # Check if roll number exists
        if StudentModel.find_by_roll_no(roll_no):
            return None
        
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
        return new_student
    
    @staticmethod
    def find_by_id(student_id):
        """Find student by ID"""
        students = load_data('students')
        for student in students:
            if student['id'] == student_id:
                return student
        return None
    
    @staticmethod
    def find_by_user_id(user_id):
        """Find student by user ID"""
        students = load_data('students')
        for student in students:
            if student.get('user_id') == user_id:
                return student
        return None
    
    @staticmethod
    def find_by_roll_no(roll_no):
        """Find student by roll number"""
        students = load_data('students')
        for student in students:
            if student['roll_no'] == roll_no:
                return student
        return None
    
    @staticmethod
    def get_all_students():
        """Get all students"""
        return load_data('students')
    
    @staticmethod
    def update_student(student_id, data):
        """Update student information"""
        students = load_data('students')
        for student in students:
            if student['id'] == student_id:
                student.update(data)
                save_data('students', students)
                return True
        return False
    
    @staticmethod
    def delete_student(student_id):
        """Delete student"""
        students = load_data('students')
        students = [s for s in students if s['id'] != student_id]
        save_data('students', students)
        return True
    
    @staticmethod
    def assign_bus(student_id, bus_id):
        """Assign bus to student"""
        return StudentModel.update_student(student_id, {'assigned_bus': bus_id})
    
    @staticmethod
    def get_unassigned_students():
        """Get students without assigned bus"""
        students = load_data('students')
        return [s for s in students if not s.get('assigned_bus')]