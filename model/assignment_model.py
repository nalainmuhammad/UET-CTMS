from utils.json_handler import load_data, save_data, get_next_id

class AssignmentModel:
    """Assignment model for student-bus assignment management"""
    
    @staticmethod
    def create_assignment(student_id, bus_id, route_id):
        """Create a new assignment"""
        assignments = load_data('assignments')
        
        # Check if student already assigned
        for assignment in assignments:
            if assignment['student_id'] == student_id:
                return None  # Student already assigned
        
        new_assignment = {
            'id': get_next_id(assignments),
            'student_id': student_id,
            'bus_id': bus_id,
            'route_id': route_id
        }
        
        assignments.append(new_assignment)
        save_data('assignments', assignments)
        return new_assignment
    
    @staticmethod
    def find_by_student_id(student_id):
        """Find assignment by student ID"""
        assignments = load_data('assignments')
        for assignment in assignments:
            if assignment['student_id'] == student_id:
                return assignment
        return None
    
    @staticmethod
    def get_all_assignments():
        """Get all assignments"""
        return load_data('assignments')
    
    @staticmethod
    def get_assignments_by_bus(bus_id):
        """Get all assignments for a specific bus"""
        assignments = load_data('assignments')
        return [a for a in assignments if a['bus_id'] == bus_id]
    
    @staticmethod
    def update_assignment(assignment_id, data):
        """Update assignment"""
        assignments = load_data('assignments')
        for assignment in assignments:
            if assignment['id'] == assignment_id:
                assignment.update(data)
                save_data('assignments', assignments)
                return True
        return False
    
    @staticmethod
    def delete_assignment(assignment_id):
        """Delete assignment"""
        assignments = load_data('assignments')
        assignments = [a for a in assignments if a['id'] != assignment_id]
        save_data('assignments', assignments)
        return True
    
    @staticmethod
    def delete_by_student_id(student_id):
        """Delete assignment by student ID"""
        assignments = load_data('assignments')
        assignments = [a for a in assignments if a['student_id'] != student_id]
        save_data('assignments', assignments)
        return True