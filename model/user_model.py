from utils.json_handler import load_data, save_data, get_next_id

class UserModel:
    """User model for authentication and user management"""
    
    @staticmethod
    def create_user(username, email, password, role='student'):
        """Create a new user"""
        users = load_data('users')
        
        # Check if email exists
        if UserModel.find_by_email(email):
            return None
        
        new_user = {
            'id': get_next_id(users),
            'username': username,
            'email': email,
            'password': password,  # In production, hash this!
            'role': role
        }
        
        users.append(new_user)
        save_data('users', users)
        return new_user
    
    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        users = load_data('users')
        for user in users:
            if user['email'] == email:
                return user
        return None
    
    @staticmethod
    def find_by_id(user_id):
        """Find user by ID"""
        users = load_data('users')
        for user in users:
            if user['id'] == user_id:
                return user
        return None
    
    @staticmethod
    def authenticate(email, password, role):
        """Authenticate user"""
        user = UserModel.find_by_email(email)
        if user and user['password'] == password and user['role'] == role:
            return user
        return None
    
    @staticmethod
    def get_all_users():
        """Get all users"""
        return load_data('users')
    
    @staticmethod
    def update_user(user_id, data):
        """Update user information"""
        users = load_data('users')
        for user in users:
            if user['id'] == user_id:
                user.update(data)
                save_data('users', users)
                return True
        return False
    
    @staticmethod
    def delete_user(user_id):
        """Delete user"""
        users = load_data('users')
        users = [u for u in users if u['id'] != user_id]
        save_data('users', users)
        return True