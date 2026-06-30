from utils.json_handler import load_data, save_data, get_next_id

class BusModel:
    """Bus model for bus data management"""
    
    @staticmethod
    def create_bus(bus_number, capacity, status='active'):
        """Create a new bus"""
        buses = load_data('buses')
        
        # Check if bus number exists
        if BusModel.find_by_number(bus_number):
            return None
        
        new_bus = {
            'id': get_next_id(buses),
            'bus_number': bus_number,
            'capacity': capacity,
            'status': status,
            'assigned_students': 0
        }
        
        buses.append(new_bus)
        save_data('buses', buses)
        return new_bus
    
    @staticmethod
    def find_by_id(bus_id):
        """Find bus by ID"""
        buses = load_data('buses')
        for bus in buses:
            if bus['id'] == bus_id:
                return bus
        return None
    
    @staticmethod
    def find_by_number(bus_number):
        """Find bus by bus number"""
        buses = load_data('buses')
        for bus in buses:
            if bus['bus_number'] == bus_number:
                return bus
        return None
    
    @staticmethod
    def get_all_buses():
        """Get all buses"""
        return load_data('buses')
    
    @staticmethod
    def update_bus(bus_id, data):
        """Update bus information"""
        buses = load_data('buses')
        for bus in buses:
            if bus['id'] == bus_id:
                bus.update(data)
                save_data('buses', buses)
                return True
        return False
    
    @staticmethod
    def delete_bus(bus_id):
        """Delete bus"""
        buses = load_data('buses')
        buses = [b for b in buses if b['id'] != bus_id]
        save_data('buses', buses)
        return True
    
    @staticmethod
    def increment_assigned_students(bus_id):
        """Increment assigned students count"""
        bus = BusModel.find_by_id(bus_id)
        if bus:
            current = bus.get('assigned_students', 0)
            return BusModel.update_bus(bus_id, {'assigned_students': current + 1})
        return False
    
    @staticmethod
    def check_capacity(bus_id):
        """Check if bus has available capacity"""
        bus = BusModel.find_by_id(bus_id)
        if bus:
            return bus.get('assigned_students', 0) < bus['capacity']
        return False