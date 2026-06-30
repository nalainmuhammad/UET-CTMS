from utils.json_handler import load_data, save_data, get_next_id

class RouteModel:
    """Route model for route data management"""
    
    @staticmethod
    def create_route(name, description, stops):
        """Create a new route"""
        routes = load_data('routes')
        
        new_route = {
            'id': get_next_id(routes),
            'name': name,
            'description': description,
            'stops': stops if isinstance(stops, list) else []
        }
        
        routes.append(new_route)
        save_data('routes', routes)
        return new_route
    
    @staticmethod
    def find_by_id(route_id):
        """Find route by ID"""
        routes = load_data('routes')
        for route in routes:
            if route['id'] == route_id:
                return route
        return None
    
    @staticmethod
    def get_all_routes():
        """Get all routes"""
        return load_data('routes')
    
    @staticmethod
    def update_route(route_id, data):
        """Update route information"""
        routes = load_data('routes')
        for route in routes:
            if route['id'] == route_id:
                route.update(data)
                save_data('routes', routes)
                return True
        return False
    
    @staticmethod
    def delete_route(route_id):
        """Delete route"""
        routes = load_data('routes')
        routes = [r for r in routes if r['id'] != route_id]
        save_data('routes', routes)
        return True