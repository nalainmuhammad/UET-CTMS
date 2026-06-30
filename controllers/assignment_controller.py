from utils.json_handler import load_data

class AssignmentController:
    """Assignment controller"""
    
    def __init__(self):
        from controllers.student_controller import StudentController
        from controllers.bus_controller import BusController
        self.student_controller = StudentController()
        self.bus_controller = BusController()
    
    def get_all_assignments(self):
        """Get all student-bus assignments"""
        students = load_data('students')
        buses = load_data('buses')
        routes = load_data('routes')
        
        assignments = []
        for student in students:
            if student.get('assigned_bus'):
                bus = next((b for b in buses if b['id'] == student['assigned_bus']), None)
                route = next((r for r in routes if r['id'] == student['route_id']), None)
                
                assignments.append({
                    'student': student,
                    'bus': bus,
                    'route': route
                })
        
        return assignments
    
    def assign_student_to_bus(self, student_id, bus_id):
        """Assign student to bus"""
        # Check bus capacity
        if not self.bus_controller.check_capacity(bus_id):
            return False, 'Bus is at full capacity!'
        
        # Assign bus to student
        success, message = self.student_controller.assign_bus(student_id, bus_id)
        
        if success:
            # Increment bus student count
            self.bus_controller.increment_assigned_students(bus_id)
        
        return success, message