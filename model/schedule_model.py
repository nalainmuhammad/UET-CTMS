from utils.json_handler import load_data, save_data, get_next_id

class ScheduleModel:
    """Schedule model for bus schedule management"""
    
    @staticmethod
    def create_schedule(route_id, departure_time, arrival_time, days):
        """Create a new schedule"""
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
        return new_schedule
    
    @staticmethod
    def find_by_id(schedule_id):
        """Find schedule by ID"""
        schedules = load_data('schedules')
        for schedule in schedules:
            if schedule['id'] == schedule_id:
                return schedule
        return None
    
    @staticmethod
    def find_by_route_id(route_id):
        """Find schedules by route ID"""
        schedules = load_data('schedules')
        return [s for s in schedules if s['route_id'] == route_id]
    
    @staticmethod
    def get_all_schedules():
        """Get all schedules"""
        return load_data('schedules')
    
    @staticmethod
    def update_schedule(schedule_id, data):
        """Update schedule"""
        schedules = load_data('schedules')
        for schedule in schedules:
            if schedule['id'] == schedule_id:
                schedule.update(data)
                save_data('schedules', schedules)
                return True
        return False
    
    @staticmethod
    def delete_schedule(schedule_id):
        """Delete schedule"""
        schedules = load_data('schedules')
        schedules = [s for s in schedules if s['id'] != schedule_id]
        save_data('schedules', schedules)
        return True