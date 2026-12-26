# Study Bud Setup Guide

## ✅ Local Setup Complete

Your Study Bud application has been successfully set up on your local machine!

### What Was Done

1. **Python Upgraded**: Updated from Python 3.9.6 to Python 3.12.16 via Homebrew
2. **Virtual Environment**: Created Python 3.12 virtual environment in `venv/`
3. **Dependencies Installed**: All packages from `requirements.txt` installed
4. **Database Configured**: SQLite database initialized with migrations
5. **Superuser Created**: Admin account ready for use
6. **README Improved**: Comprehensive documentation added

### Quick Start

#### 1. Activate Virtual Environment

```bash
cd /Users/basudev8/projects/studybud-app
source venv/bin/activate
```

#### 2. Run Development Server

```bash
python manage.py runserver
```

The server will start at `http://localhost:8000`

#### 3. Access Admin Panel

- **URL**: http://localhost:8000/admin
- **Email**: admin@studybud.com
- **Password**: admin123

### Project Structure

```
studybud-app/
├── venv/                 # Python virtual environment
├── studybud/             # Project configuration
│   ├── settings.py       # Django settings
│   ├── urls.py           # URL routing
│   ├── wsgi.py           # WSGI config
│   └── asgi.py           # ASGI config
├── base/                 # Main app
│   ├── models.py         # User, Room, Message, Topic models
│   ├── views.py          # View logic
│   ├── forms.py          # Django forms
│   ├── api/              # REST API endpoints
│   └── migrations/       # Database migrations
├── templates/            # HTML templates
├── static/               # CSS, JS, images
├── manage.py             # Django CLI
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
└── db.sqlite3            # SQLite database

```

### Available Commands

```bash
# Run development server
python manage.py runserver

# Create new migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create a new superuser
python manage.py createsuperuser

# Run tests
python manage.py test

# Access Django shell
python manage.py shell

# Collect static files (production)
python manage.py collectstatic
```

### Tech Stack

- **Framework**: Django 5.0.4
- **REST API**: Django REST Framework 3.15.1
- **Database**: SQLite (dev) / PostgreSQL (production)
- **Image Handling**: Pillow 10.3.0
- **CORS Support**: django-cors-headers 4.3.1
- **Python**: 3.12.16

### Key Features

- 👥 Custom User model with email authentication
- 📚 Study rooms organized by topics
- 💬 Real-time messaging between users
- 👤 User profiles with avatars
- 📊 Participant tracking
- 🔌 RESTful API with CORS support

### Common Tasks

#### Add Sample Data

```bash
python manage.py shell
>>> from base.models import Topic, Room, User
>>> user = User.objects.first()
>>> topic = Topic.objects.create(name='Python')
>>> room = Room.objects.create(name='Learn Python', host=user, topic=topic)
```

#### Reset Database (Development Only)

```bash
rm db.sqlite3
python manage.py migrate
python manage.py shell << EOF
from django.contrib.auth import get_user_model
User = get_user_model()
User.objects.create_superuser(email='admin@studybud.com', username='admin', password='admin123')
EOF
```

#### Troubleshooting

**Port 8000 already in use?**
```bash
python manage.py runserver 8001
```

**Static files not loading?**
```bash
python manage.py collectstatic --noinput
```

**Database locked?**
```bash
rm db.sqlite3
python manage.py migrate
```

### Environment Setup Reference

If you need to recreate the setup from scratch:

```bash
# Install Python 3.12 (if not already installed)
brew install python@3.12

# Create virtual environment
/opt/homebrew/bin/python3.12 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup database
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver
```

### Next Steps

1. **Explore the Admin Panel**: Create topics, rooms, and test user functionality
2. **Check the API**: Visit http://localhost:8000/api/ to see REST endpoints
3. **Review Templates**: Check `templates/` directory for HTML structure
4. **Build Frontend**: Create a React or Vue frontend to consume the API
5. **Deployment**: Use the existing Render configuration for production deployment

### Support

For issues or questions:
1. Check Django docs: https://docs.djangoproject.com/
2. Check DRF docs: https://www.django-rest-framework.org/
3. Review the README.md for more details

Happy coding! 🚀
