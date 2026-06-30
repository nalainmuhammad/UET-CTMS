from utils.json_handler import load_data

class DashboardController:
    """Dashboard controller"""
    
    def get_dashboard_stats(self):
        """Get dashboard statistics"""
        students = load_data('students')
        drivers = load_data('drivers')
        buses = load_data('buses')
        routes = load_data('routes')
        feedbacks = load_data('feedback')
        
        # Calculate bus utilization
        total_capacity = sum(b.get('capacity', 0) for b in buses)
        total_assigned = sum(b.get('assigned_students', 0) for b in buses)
        utilization = (total_assigned / total_capacity * 100) if total_capacity > 0 else 0
        
        # Calculate average feedback rating
        avg_rating = 0
        if feedbacks:
            avg_rating = sum(f.get('rating', 0) for f in feedbacks) / len(feedbacks)
        
        return {
            'total_students': len(students),
            'total_drivers': len(drivers),
            'total_buses': len(buses),
            'total_routes': len(routes),
            'total_feedback': len(feedbacks),
            'bus_utilization': round(utilization, 2),
            'avg_rating': round(avg_rating, 2)
        }
    
    def get_analytics_data(self):
        """Get detailed analytics data"""
        students = load_data('students')
        buses = load_data('buses')
        routes = load_data('routes')
        attendance = load_data('attendance')
        feedbacks = load_data('feedback')
        
        # Route-wise student distribution
        route_distribution = {}
        for route in routes:
            count = sum(1 for s in students if s.get('route_id') == route['id'])
            route_distribution[route['name']] = count
        
        # Bus-wise capacity
        bus_capacity = []
        for bus in buses:
            bus_capacity.append({
                'bus_number': bus['bus_number'],
                'capacity': bus['capacity'],
                'assigned': bus.get('assigned_students', 0),
                'available': bus['capacity'] - bus.get('assigned_students', 0)
            })
        
        # Recent attendance summary
        today_attendance = [a for a in attendance if a.get('type') == 'student']
        total_days = len(set(a.get('date') for a in today_attendance))
        
        return {
            'route_distribution': route_distribution,
            'bus_capacity': bus_capacity,
            'total_attendance_days': total_days,
            'feedbacks': feedbacks[-5:] if len(feedbacks) > 5 else feedbacks  # Last 5 feedbacks
        }