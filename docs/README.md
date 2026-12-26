# Study Bud 📚

A Discord-like collaborative learning platform built with Django. Create study rooms, connect with peers, and engage in real-time discussions around different study topics.

**Live Demo:** https://studybud-customuser.onrender.com/

## Features

- **Study Rooms**: Create or join study rooms organized by topics
- **Real-time Chat**: Discuss with peers in dedicated rooms
- **User Profiles**: Customize your profile with avatar and bio
- **Topic Organization**: Browse and filter rooms by topics
- **Participant Tracking**: See who's actively studying in each room

## Tech Stack

- **Backend**: Django 5.0, Django REST Framework
- **Database**: SQLite (development) / PostgreSQL (production)
- **API**: RESTful API with CORS support
- **Image Handling**: Pillow for avatar uploads

## Prerequisites

- Python 3.10+
- pip (Python package manager)

## Local Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd studybud-app
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

Apply migrations:

```bash
python manage.py migrate
```

Create a superuser account (for admin access):

```bash
python manage.py createsuperuser
```

### 5. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## Usage

- **Admin Panel**: http://localhost:8000/admin (use superuser credentials)
- **Home Page**: http://localhost:8000
- **API Documentation**: Check the API endpoints at `/api/`

## Project Structure

```
studybud-app/
├── studybud/           # Project configuration
│   ├── settings.py     # Django settings
│   ├── urls.py         # URL routing
│   └── wsgi.py         # WSGI configuration
├── base/               # Main application
│   ├── models.py       # Data models (User, Room, Message, Topic)
│   ├── views.py        # View logic
│   ├── forms.py        # Django forms
│   ├── api/            # REST API endpoints
│   └── migrations/     # Database migrations
├── templates/          # HTML templates
├── static/             # Static files (CSS, JS, images)
├── manage.py           # Django CLI
└── requirements.txt    # Python dependencies
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/rooms/` | List all rooms |
| POST | `/api/rooms/` | Create a new room |
| GET | `/api/rooms/<id>/` | Get room details |
| GET | `/api/users/` | List all users |
| GET | `/api/messages/` | List all messages |

## Environment Variables

For production deployment, set these environment variables:

```bash
DEBUG=False
SECRET_KEY=<your-secret-key>
PORT=8000
ALLOWED_HOSTS=your-domain.com
```

## Deployment

The app is currently deployed on [Render](https://render.com/). To deploy your own instance:

1. Create a Render account
2. Connect your GitHub repository
3. Set up environment variables in Render dashboard
4. Deploy the service

## Common Issues

**Migration errors**: Try running `python manage.py makemigrations` before `migrate`

**Static files not loading**: Run `python manage.py collectstatic`

**Database locked**: Remove `db.sqlite3` and re-run migrations (dev only)

## Development

### Running Tests

```bash
python manage.py test
```

### Creating New Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## License

This project is open source. Feel free to use it as a learning resource.

## Author

Created as a learning project to understand Django, REST APIs, and real-time collaboration platforms.
