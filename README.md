# Student Record Management System

A full-stack web application for managing student academic records using Django, HTML, CSS, JavaScript, and PostgreSQL.

## Features

- User authentication with role-based access control (Admin, Teacher, Student)
- CRUD operations for students, courses, and enrollments
- Secure data storage and retrieval
- Responsive web interface

## Setup Instructions

1. **Install Dependencies:**
   - Python 3.x
   - PostgreSQL (for production)

   ```bash
   pip install django psycopg2-binary
   ```

2. **Clone or Download the Project:**
   - Ensure the `student_records` directory is in your project folder.

3. **Database Configuration:**
   - For development (SQLite): Already configured.
   - For production (PostgreSQL): Uncomment the PostgreSQL settings in `student_records/settings.py` and update credentials.

4. **Run Migrations:**
   ```bash
   cd student_records
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create Superuser:**
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect Static Files:**
   ```bash
   python manage.py collectstatic
   ```

7. **Run the Server:**
   ```bash
   python manage.py runserver
   ```

8. **Access the Application:**
   - The application is currently running at: http://127.0.0.1:8000/
   - Login at /accounts/login/
   - Admin interface at /admin/

## Usage

- **Admins** can create/edit/delete students and courses.
- **Teachers** can view students and enroll them in courses.
- **Students** can view their own records.

## Security Notes

- Use strong passwords.
- In production, set DEBUG=False and configure ALLOWED_HOSTS.
- Use HTTPS.
- Regularly update dependencies.

## Technologies Used

- Django 5.2.9
- PostgreSQL (or SQLite for dev)
- HTML5, CSS3, JavaScript
