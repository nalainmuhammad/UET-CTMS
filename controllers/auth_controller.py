from utils.json_handler import load_data, save_data, get_next_id

class AuthController:
    def register(self, username, email, password, role='student'):
        """Register a new user"""
        users = load_data('users')
        
        # Check if email already exists
        for user in users:
            if user.get('email', '').lower().strip() == email.lower().strip():
                return False, 'Email already registered'
        
        # Check if username already exists
        for user in users:
            if user.get('username', '').lower().strip() == username.lower().strip():
                return False, 'Username already taken'
        
        # Create new user
        new_user = {
            'id': get_next_id(users),
            'username': username,
            'email': email,
            'password': password,
            'role': role
        }
        
        users.append(new_user)
        save_data('users', users)
        
        return True, 'Registration successful! Please login.'
    
    def login(self, email, password, role):
        """Login user"""
        users = load_data('users')
        
        print(f"[AUTH] Attempting login with email='{email}', role='{role}'")
        print(f"[AUTH] Total users in database: {len(users)}")
        
        for user in users:
            print(f"[AUTH] Checking user: {user.get('email')} / {user.get('role')}")
            
            # Strip and compare
            db_email = str(user.get('email', '')).strip().lower()
            db_password = str(user.get('password', '')).strip()
            db_role = str(user.get('role', '')).strip().lower()
            
            input_email = str(email).strip().lower()
            input_password = str(password).strip()
            input_role = str(role).strip().lower()
            
            print(f"[AUTH] Comparing: '{db_email}' == '{input_email}' and '{db_role}' == '{input_role}'")
            
            if db_email == input_email and db_password == input_password and db_role == input_role:
                print(f"[AUTH] ✓ Login successful for {email}")
                return True, user
        
        print(f"[AUTH] ✗ Login failed - no matching user found")
        return False, None
    
    def get_user_by_id(self, user_id):
        """Get user by ID"""
        users = load_data('users')
        for user in users:
            if user.get('id') == user_id:
                return user
        return None