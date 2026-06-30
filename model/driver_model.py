from utils.json_handler import load_data, save_data, get_next_id

class DriverModel:
    """Driver model for driver data management"""
    
    @staticmethod
    def create_driver(name, license, phone):
        """Create a new driver"""
        drivers = load_data('drivers')
        
        # Check if license exists
        if DriverModel.find_by_license(license):
            return None
        
        new_driver = {
            'id': get_next_id(drivers),
            'name': name,
            'license': license,
            'phone': phone,
            'assigned_bus': None
        }
        
        drivers.append(new_driver)
        save_data('drivers', drivers)
        return new_driver
    
    @staticmethod
    def find_by_id(driver_id):
        """Find driver by ID"""
        drivers = load_data('drivers')
        for driver in drivers:
            if driver['id'] == driver_id:
                return driver
        return None
    
    @staticmethod
    def find_by_license(license):
        """Find driver by license number"""
        drivers = load_data('drivers')
        for driver in drivers:
            if driver['license'] == license:
                return driver
        return None
    
    @staticmethod
    def get_all_drivers():
        """Get all drivers"""
        return load_data('drivers')
    
    @staticmethod
    def update_driver(driver_id, data):
        """Update driver information"""
        drivers = load_data('drivers')
        for driver in drivers:
            if driver['id'] == driver_id:
                driver.update(data)
                save_data('drivers', drivers)
                return True
        return False
    
    @staticmethod
    def delete_driver(driver_id):
        """Delete driver"""
        drivers = load_data('drivers')
        drivers = [d for d in drivers if d['id'] != driver_id]
        save_data('drivers', drivers)
        return True