from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime
import os
from functools import wraps

from controllers.auth_controller import AuthController
from controllers.student_controller import StudentController
from controllers.driver_controller import DriverController
from controllers.bus_controller import BusController
from controllers.route_controller import RouteController
from controllers.assignment_controller import AssignmentController
from controllers.schedule_controller import ScheduleController
from controllers.feedback_controller import FeedbackController
from controllers.attendance_controller import AttendanceController
from controllers.dashboard_controller import DashboardController
from controllers.emergency_controller import EmergencyController

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Initialize controllers
auth_controller = AuthController()
student_controller = StudentController()
driver_controller = DriverController()
bus_controller = BusController()
route_controller = RouteController()
assignment_controller = AssignmentController()
schedule_controller = ScheduleController()
feedback_controller = FeedbackController()
attendance_controller = AttendanceController()
dashboard_controller = DashboardController()
emergency_controller = EmergencyController()

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Admin required decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'warning')
            return redirect(url_for('login'))
        if session.get('role') != 'admin':
            flash('Admin access required', 'danger')
            return redirect(url_for('student_dashboard'))
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        try:
            username = request.form.get('username', '').strip()
            email = request.form.get('email', '').strip()
            password = request.form.get('password', '').strip()
            
            if not username or not email or not password:
                flash('All fields are required', 'danger')
                return render_template('register.html')
            
            role = 'student'  # Default role for registration
            
            success, message = auth_controller.register(username, email, password, role)
            if success:
                flash(message, 'success')
                return redirect(url_for('login'))
            else:
                flash(message, 'danger')
        except Exception as e:
            flash(f'Registration error: {str(e)}', 'danger')
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        print("=== LOGIN DEBUG ===")
        print(f"Form data: {dict(request.form)}")
        
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role', 'student')
        
        print(f"Email: '{email}'")
        print(f"Password: '{password}'")
        print(f"Role: '{role}'")
        print("==================")
        
        success, user = auth_controller.login(email, password, role)
        
        print(f"Login result - Success: {success}")
        if success:
            print(f"User: {user}")
        print("==================")
        
        if success:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            
            if user['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            else:
                # Check if student has completed registration
                student = student_controller.get_student_by_user_id(user['id'])
                if not student:
                    return redirect(url_for('student_registration'))
                return redirect(url_for('student_dashboard'))
        else:
            flash('Invalid credentials', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('index'))

@app.route('/student/register', methods=['GET', 'POST'])
@login_required
def student_registration():
    if session.get('role') != 'student':
        return redirect(url_for('admin_dashboard'))
    
    # Check if already registered
    existing_student = student_controller.get_student_by_user_id(session['user_id'])
    if existing_student:
        flash('You are already registered', 'info')
        return redirect(url_for('student_dashboard'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        roll_no = request.form.get('roll_no')
        phone = request.form.get('phone')
        address = request.form.get('address')
        route_id = request.form.get('route_id')
        
        success, message = student_controller.add_student(
            session['user_id'], name, roll_no, phone, address, int(route_id)
        )
        
        if success:
            flash(message, 'success')
            return redirect(url_for('student_dashboard'))
        else:
            flash(message, 'danger')
    
    routes = route_controller.get_all_routes()
    return render_template('student_registration.html', routes=routes)

@app.route('/student/dashboard')
@login_required
def student_dashboard():
    if session.get('role') != 'student':
        return redirect(url_for('admin_dashboard'))
    
    student = student_controller.get_student_by_user_id(session['user_id'])
    if not student:
        return redirect(url_for('student_registration'))
    
    route = route_controller.get_route_by_id(student['route_id'])
    bus = bus_controller.get_bus_by_id(student['assigned_bus']) if student.get('assigned_bus') else None
    
    return render_template('student_dashboard.html', student=student, route=route, bus=bus)

@app.route('/student/schedules')
@login_required
def schedules():
    if session.get('role') != 'student':
        return redirect(url_for('admin_dashboard'))
    
    student = student_controller.get_student_by_user_id(session['user_id'])
    schedules_list = schedule_controller.get_all_schedules()
    routes = route_controller.get_all_routes()
    
    return render_template('schedule.html', schedules=schedules_list, routes=routes, student=student)

@app.route('/student/feedback', methods=['GET', 'POST'])
@login_required
def feedback():
    if session.get('role') != 'student':
        return redirect(url_for('admin_dashboard'))
    
    if request.method == 'POST':
        rating = int(request.form.get('rating'))
        comments = request.form.get('comments')
        
        success, message = feedback_controller.add_feedback(session['user_id'], rating, comments)
        flash(message, 'success' if success else 'danger')
        return redirect(url_for('feedback'))
    
    return render_template('feedback.html')

@app.route('/student/attendance')
@login_required
def view_attendance():
    if session.get('role') != 'student':
        return redirect(url_for('admin_dashboard'))
    
    student = student_controller.get_student_by_user_id(session['user_id'])
    if not student:
        return redirect(url_for('student_registration'))
    
    attendance_records = attendance_controller.get_student_attendance(student['id'])
    stats = attendance_controller.calculate_attendance_stats(attendance_records)
    
    return render_template('view_attendance.html', records=attendance_records, stats=stats)

# Admin Routes
@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    stats = dashboard_controller.get_dashboard_stats()
    return render_template('dashboard.html', stats=stats)

@app.route('/admin/students')
@admin_required
def view_students():
    # Get search query from URL parameters
    search_query = request.args.get('search', '').strip()

    # Filter students using the controller
    students = student_controller.get_filtered_students(search_query) if search_query else student_controller.get_all_students()

    routes = route_controller.get_all_routes()
    buses = bus_controller.get_all_buses()

    return render_template(
        'view_students.html', 
        students=students, 
        routes=routes, 
        buses=buses,
        search=search_query  # ✅ Pass search to template
    )

@app.route('/admin/students/add', methods=['POST'])
@admin_required
def add_student():
    name = request.form.get('name')
    roll_no = request.form.get('roll_no')
    phone = request.form.get('phone')
    address = request.form.get('address')
    route_id = request.form.get('route_id')
    
    success, message = student_controller.add_student(None, name, roll_no, phone, address, int(route_id))
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('view_students'))

@app.route('/admin/students/delete/<int:student_id>')
@admin_required
def delete_student(student_id):
    success, message = student_controller.delete_student(student_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('view_students'))

@app.route('/admin/drivers')
@admin_required
def manage_drivers():
    drivers = driver_controller.get_all_drivers()
    buses = bus_controller.get_all_buses()
    return render_template('manage_drivers.html', drivers=drivers, buses=buses)

@app.route('/admin/drivers/add', methods=['POST'])
@admin_required
def add_driver():
    name = request.form.get('name')
    license = request.form.get('license')
    phone = request.form.get('phone')
    
    success, message = driver_controller.add_driver(name, license, phone)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('manage_drivers'))

@app.route('/admin/drivers/delete/<int:driver_id>')
@admin_required
def delete_driver(driver_id):
    success, message = driver_controller.delete_driver(driver_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('manage_drivers'))

@app.route('/admin/buses')
@admin_required
def manage_buses():
    buses = bus_controller.get_all_buses()
    return render_template('manage_buses.html', buses=buses)

@app.route('/admin/buses/add', methods=['POST'])
@admin_required
def add_bus():
    bus_number = request.form.get('bus_number')
    capacity = int(request.form.get('capacity'))
    status = request.form.get('status')
    
    success, message = bus_controller.add_bus(bus_number, capacity, status)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('manage_buses'))

@app.route('/admin/buses/delete/<int:bus_id>')
@admin_required
def delete_bus(bus_id):
    success, message = bus_controller.delete_bus(bus_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('manage_buses'))

@app.route('/admin/routes')
@admin_required
def manage_routes():
    routes = route_controller.get_all_routes()
    return render_template('manage_routes.html', routes=routes)

@app.route('/admin/routes/add', methods=['POST'])
@admin_required
def add_route():
    name = request.form.get('name')
    description = request.form.get('description')
    stops = request.form.get('stops')
    
    success, message = route_controller.add_route(name, description, stops)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('manage_routes'))

@app.route('/admin/routes/delete/<int:route_id>')
@admin_required
def delete_route(route_id):
    success, message = route_controller.delete_route(route_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('manage_routes'))

@app.route('/admin/assignments')
@admin_required
def bus_assignment():
    students = student_controller.get_unassigned_students()
    buses = bus_controller.get_all_buses()
    assignments = assignment_controller.get_all_assignments()
    routes = route_controller.get_all_routes()
    
    return render_template('bus_assignment.html', students=students, buses=buses, 
                         assignments=assignments, routes=routes)

@app.route('/admin/assignments/assign', methods=['POST'])
@admin_required
def assign_student():
    student_id = int(request.form.get('student_id'))
    bus_id = int(request.form.get('bus_id'))
    
    success, message = assignment_controller.assign_student_to_bus(student_id, bus_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('bus_assignment'))

@app.route('/admin/schedules')
@admin_required
def manage_schedules():
    schedules_list = schedule_controller.get_all_schedules()
    routes = route_controller.get_all_routes()
    return render_template('manage_schedules.html', schedules=schedules_list, routes=routes)

@app.route('/admin/schedules/add', methods=['POST'])
@admin_required
def add_schedule():
    route_id = int(request.form.get('route_id'))
    departure_time = request.form.get('departure_time')
    arrival_time = request.form.get('arrival_time')
    days = request.form.get('days')
    
    success, message = schedule_controller.add_schedule(route_id, departure_time, arrival_time, days)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('manage_schedules'))

@app.route('/admin/schedules/delete/<int:schedule_id>')
@admin_required
def delete_schedule(schedule_id):
    success, message = schedule_controller.delete_schedule(schedule_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('manage_schedules'))

@app.route('/admin/feedback')
@admin_required
def view_all_feedback():
    feedbacks = feedback_controller.get_all_feedback()
    return render_template('view_feedback.html', feedbacks=feedbacks)

@app.route('/admin/attendance/mark', methods=['GET', 'POST'])
@admin_required
def mark_attendance():
    if request.method == 'POST':
        attendance_type = request.form.get('type')
        date = request.form.get('date') or datetime.now().strftime('%Y-%m-%d')
        
        if attendance_type == 'student':
            students = student_controller.get_all_students()
            for student in students:
                status = request.form.get(f'status_{student["id"]}')
                if status:
                    attendance_controller.mark_student_attendance(student['id'], date, status)
            flash('Student attendance marked successfully', 'success')
        else:
            drivers = driver_controller.get_all_drivers()
            for driver in drivers:
                status = request.form.get(f'status_{driver["id"]}')
                if status:
                    attendance_controller.mark_driver_attendance(driver['id'], date, status)
            flash('Driver attendance marked successfully', 'success')
        
        return redirect(url_for('mark_attendance'))
    
    students = student_controller.get_all_students()
    drivers = driver_controller.get_all_drivers()
    return render_template('mark_attendance.html', students=students, drivers=drivers, now=datetime.now())

@app.route('/admin/attendance/history')
@admin_required
def attendance_history():
    date = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
    attendance_type = request.args.get('type', 'student')
    
    records = attendance_controller.get_attendance_by_date(date, attendance_type)
    students = student_controller.get_all_students()
    drivers = driver_controller.get_all_drivers()
    
    return render_template('attendance_history.html', records=records, date=date, 
                         type=attendance_type, students=students, drivers=drivers)

@app.route('/admin/analytics')
@admin_required
def analytics():
    stats = dashboard_controller.get_analytics_data()
    return render_template('analytics.html', stats=stats)

# Student Emergency Routes
@app.route('/student/emergency', methods=['GET', 'POST'])
@login_required
def student_emergency():
    if session.get('role') != 'student':
        return redirect(url_for('admin_dashboard'))
    
    student = student_controller.get_student_by_user_id(session['user_id'])
    if not student:
        return redirect(url_for('student_registration'))
    
    if request.method == 'POST':
        emergency_type = request.form.get('emergency_type')
        location = request.form.get('location')
        description = request.form.get('description')
        phone = request.form.get('phone')
        
        success, message = emergency_controller.add_emergency(
            student['id'], emergency_type, location, description, phone
        )
        flash(message, 'success' if success else 'danger')
        return redirect(url_for('student_emergency'))
    
    my_emergencies = emergency_controller.get_student_emergencies(student['id'])
    print(f"DEBUG: my_emergencies = {my_emergencies}")  # Add this line
    
    return render_template('student_emergency.html', student=student, emergencies=my_emergencies)

# Admin Emergency Routes
@app.route('/admin/emergencies')
@admin_required
def view_emergencies():
    emergencies = emergency_controller.get_all_emergencies()
    return render_template('admin_emergencies.html', emergencies=emergencies)

@app.route('/admin/emergencies/update/<int:emergency_id>/<status>')
@admin_required
def update_emergency_status(emergency_id, status):
    success, message = emergency_controller.update_emergency_status(emergency_id, status)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('view_emergencies'))

@app.route('/admin/emergencies/delete/<int:emergency_id>')
@admin_required
def delete_emergency(emergency_id):
    success, message = emergency_controller.delete_emergency(emergency_id)
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('view_emergencies'))

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        # Here you could save the contact message to a file or send an email
        # For now, we'll just show a success message
        flash('Thank you for contacting us! We will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.route('/faq')
def faq():
    return render_template('faq.html')

if __name__ == '__main__':
    # Create data directory if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
    
    app.run(debug=True)