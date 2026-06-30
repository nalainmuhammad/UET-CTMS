from utils.json_handler import load_data, save_data, get_next_id

class ScheduleController:
    """Schedule controller"""
    
    def get_all_schedules(self):
        """Get all schedules with route names"""
        schedules = load_data('schedules')
        routes = load_data('routes')
    
        # Create a route lookup dictionary
        route_dict = {route['id']: route['name'] for route in routes}
    
        # Add route names to schedules
        for schedule in schedules:
            schedule['route_name'] = route_dict.get(schedule['route_id'], 'Unknown Route')
    
        return schedules
    
    def get_schedule_by_id(self, schedule_id):
        """Get schedule by ID"""
        schedules = load_data('schedules')
        for schedule in schedules:
            if schedule['id'] == schedule_id:
                return schedule
        return None
    
    def add_schedule(self, route_id, departure_time, arrival_time, days):
        """Add new schedule"""
        schedules = load_data('schedules')
        
        new_schedule = {
            'id': get_next_id(schedules),
            'route_id': route_id,
            'departure_time': departure_time,
            'arrival_time': arrival_time,
            'days': days
        }
        
        schedules.append(new_schedule)
        save_data('schedules', schedules)
        
        return True, 'Schedule added successfully!'
    
    def update_schedule(self, schedule_id, data):
        """Update schedule"""
        schedules = load_data('schedules')
        
        for schedule in schedules:
            if schedule['id'] == schedule_id:
                schedule.update(data)
                save_data('schedules', schedules)
                return True, 'Schedule updated successfully!'
        
        return False, 'Schedule not found'
    
    def delete_schedule(self, schedule_id):
        """Delete schedule"""
        schedules = load_data('schedules')
        schedules = [s for s in schedules if s['id'] != schedule_id]
        save_data('schedules', schedules)
        
        return True, 'Schedule deleted successfully!'