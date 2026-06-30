from utils.json_handler import load_data, save_data, get_next_id
from datetime import datetime

class EmergencyController:
    """Emergency controller"""
    
    def get_all_emergencies(self):
        """Get all emergency reports"""
        emergencies = load_data('emergencies')
        students = load_data('students')
        
        # Add student names to emergencies
        student_dict = {s['id']: s['name'] for s in students}
        
        for emergency in emergencies:
            emergency['student_name'] = student_dict.get(emergency['student_id'], 'Unknown')
        
        return emergencies
    
    def get_emergency_by_id(self, emergency_id):
        """Get emergency by ID"""
        emergencies = load_data('emergencies')
        for emergency in emergencies:
            if emergency['id'] == emergency_id:
                return emergency
        return None
    
    def get_student_emergencies(self, student_id):
        """Get emergencies reported by a student"""
        emergencies = load_data('emergencies')
        return [e for e in emergencies if e['student_id'] == student_id]
    
    def add_emergency(self, student_id, emergency_type, location, description, phone):
        """Add new emergency report"""
        emergencies = load_data('emergencies')
        
        new_emergency = {
            'id': get_next_id(emergencies),
            'student_id': student_id,
            'emergency_type': emergency_type,
            'location': location,
            'description': description,
            'phone': phone,
            'status': 'pending',
            'reported_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        emergencies.append(new_emergency)
        save_data('emergencies', emergencies)
        
        return True, 'Emergency reported successfully! Help is on the way.'
    
    def update_emergency_status(self, emergency_id, status):
        """Update emergency status"""
        emergencies = load_data('emergencies')
        
        for emergency in emergencies:
            if emergency['id'] == emergency_id:
                emergency['status'] = status
                emergency['updated_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                save_data('emergencies', emergencies)
                return True, 'Emergency status updated successfully!'
        
        return False, 'Emergency not found'
    
    def delete_emergency(self, emergency_id):
        """Delete emergency"""
        emergencies = load_data('emergencies')
        emergencies = [e for e in emergencies if e['id'] != emergency_id]
        save_data('emergencies', emergencies)
        
        return True, 'Emergency deleted successfully!'