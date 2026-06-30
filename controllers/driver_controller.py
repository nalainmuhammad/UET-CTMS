from utils.json_handler import load_data, save_data, get_next_id

class DriverController:
    """Driver controller"""
    
    def get_all_drivers(self):
        """Get all drivers"""
        return load_data('drivers')
    
    def get_driver_by_id(self, driver_id):
        """Get driver by ID"""
        drivers = load_data('drivers')
        for driver in drivers:
            if driver['id'] == driver_id:
                return driver
        return None
    
    def add_driver(self, name, license, phone):
        """Add new driver"""
        drivers = load_data('drivers')
        
        # Check if license already exists
        for driver in drivers:
            if driver['license'] == license:
                return False, 'License number already exists'
        
        new_driver = {
            'id': get_next_id(drivers),
            'name': name,
            'license': license,
            'phone': phone,
            'assigned_bus': None
        }
        
        drivers.append(new_driver)
        save_data('drivers', drivers)
        
        return True, 'Driver added successfully!'
    
    def update_driver(self, driver_id, data):
        """Update driver information"""
        drivers = load_data('drivers')
        
        for driver in drivers:
            if driver['id'] == driver_id:
                driver.update(data)
                save_data('drivers', drivers)
                return True, 'Driver updated successfully!'
        
        return False, 'Driver not found'
    
    def delete_driver(self, driver_id):
        """Delete driver"""
        drivers = load_data('drivers')
        drivers = [d for d in drivers if d['id'] != driver_id]
        save_data('drivers', drivers)
        
        return True, 'Driver deleted successfully!'