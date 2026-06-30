from utils.json_handler import load_data, save_data, get_next_id

class BusController:
    """Bus controller"""
    
    def get_all_buses(self):
        """Get all buses"""
        return load_data('buses')
    
    def get_bus_by_id(self, bus_id):
        """Get bus by ID"""
        buses = load_data('buses')
        for bus in buses:
            if bus['id'] == bus_id:
                return bus
        return None
    
    def add_bus(self, bus_number, capacity, status='active'):
        """Add new bus"""
        buses = load_data('buses')
        
        # Check if bus number already exists
        for bus in buses:
            if bus['bus_number'] == bus_number:
                return False, 'Bus number already exists'
        
        new_bus = {
            'id': get_next_id(buses),
            'bus_number': bus_number,
            'capacity': capacity,
            'status': status,
            'assigned_students': 0
        }
        
        buses.append(new_bus)
        save_data('buses', buses)
        
        return True, 'Bus added successfully!'
    
    def update_bus(self, bus_id, data):
        """Update bus information"""
        buses = load_data('buses')
        
        for bus in buses:
            if bus['id'] == bus_id:
                bus.update(data)
                save_data('buses', buses)
                return True, 'Bus updated successfully!'
        
        return False, 'Bus not found'
    
    def delete_bus(self, bus_id):
        """Delete bus"""
        buses = load_data('buses')
        buses = [b for b in buses if b['id'] != bus_id]
        save_data('buses', buses)
        
        return True, 'Bus deleted successfully!'
    
    def increment_assigned_students(self, bus_id):
        """Increment assigned students count"""
        buses = load_data('buses')
        
        for bus in buses:
            if bus['id'] == bus_id:
                bus['assigned_students'] = bus.get('assigned_students', 0) + 1
                save_data('buses', buses)
                return True
        
        return False
    
    def check_capacity(self, bus_id):
        """Check if bus has available capacity"""
        bus = self.get_bus_by_id(bus_id)
        if bus:
            return bus.get('assigned_students', 0) < bus['capacity']
        return False