from utils.json_handler import load_data, save_data, get_next_id

class RouteController:
    """Route controller"""
    
    def get_all_routes(self):
        """Get all routes"""
        return load_data('routes')
    
    def get_route_by_id(self, route_id):
        """Get route by ID"""
        routes = load_data('routes')
        for route in routes:
            if route['id'] == route_id:
                return route
        return None
    
    def add_route(self, name, description, stops):
        """Add new route"""
        routes = load_data('routes')
        
        # Convert stops string to list
        stops_list = [s.strip() for s in stops.split(',')]
        
        new_route = {
            'id': get_next_id(routes),
            'name': name,
            'description': description,
            'stops': stops_list
        }
        
        routes.append(new_route)
        save_data('routes', routes)
        
        return True, 'Route added successfully!'
    
    def update_route(self, route_id, data):
        """Update route information"""
        routes = load_data('routes')
        
        for route in routes:
            if route['id'] == route_id:
                route.update(data)
                save_data('routes', routes)
                return True, 'Route updated successfully!'
        
        return False, 'Route not found'
    
    def delete_route(self, route_id):
        """Delete route"""
        routes = load_data('routes')
        routes = [r for r in routes if r['id'] != route_id]
        save_data('routes', routes)
        
        return True, 'Route deleted successfully!'