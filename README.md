# JobBoard API (Django + DRF + JWT + PostgreSQL)

Pure REST API with two roles (candidate/recruiter): register/login (JWT), post jobs (recruiter), apply to jobs (candidate), list applicants (owner recruiter only), notifications on application.

## Database Creation
You can create database using psql -U posgtres and create database and user there.

## Run
Create Database and store it credentials in .env file in the project directory or just change the defaults if you want to in settings.py file

To create migrations in database
Use python manage.py makemigrations command 
than run this application at your end using 
python manage.py runserver
```
API: http://localhost:8000/

### Auth
- Register: `POST /api/auth/register/` {username,email,role,password}
- Login (JWT): `POST /api/auth/login/` {username,password} -> access, refresh
- Refresh: `POST /api/auth/refresh/` {refresh}

### Jobs
- List jobs: `GET /api/jobs/` (auth)
- Create job (recruiter): `POST /api/jobs/` {title,description,location}
- Apply to job (candidate): `POST /api/jobs/{id}/apply/`
- List applicants (owner recruiter): `GET /api/jobs/{id}/applications/`

### Notifications
- List: `GET /api/notifications/`
- Mark all read: `POST /api/notifications/read-all/`
```

It can be further deployed by using docker so docker files are present.