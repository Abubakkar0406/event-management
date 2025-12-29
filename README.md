# Event Management System

A full-stack Event Management application with CRUD operations, built with **Django REST Framework** (backend) and **Next.js** (frontend).

## 🚀 Features

- **User Authentication** - JWT-based authentication
- **Event CRUD Operations** - Create, Read, Update, Delete events
- **Search & Filter** - Search events by title/venue and filter by upcoming/past
- **Modern UI** - Responsive design with Tailwind CSS
- **SQLite Database** - Easy setup database (can be changed to PostgreSQL for production)

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd event-management
```

### 2. Backend Setup (Django)

#### Navigate to backend directory

```bash
cd backend
```

#### Create and activate virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Install dependencies

```bash
pip install -r requirements.txt
```

#### Database Setup

The application uses SQLite by default for easy setup. The database file will be created automatically.

For production, you can switch to PostgreSQL by updating `backend/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'eventdb',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

#### Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

#### Create superuser (for admin access)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

#### Run the development server

```bash
python manage.py runserver
```

The backend API will be available at `http://127.0.0.1:8000/`

### 3. Frontend Setup (Next.js)

#### Navigate to frontend directory (in a new terminal)

```bash
cd frontend
```

#### Install dependencies

```bash
npm install
# or
yarn install
```

#### Run the development server

```bash
npm run dev
# or
yarn dev
```

The frontend will be available at `http://localhost:3000/`

## 📚 API Endpoints

### Authentication

- `POST /api/auth/login/` - Login (get JWT token)
- `POST /api/auth/refresh/` - Refresh JWT token

### Events

- `GET /api/events/` - Get all events
- `GET /api/events/{id}/` - Get single event
- `POST /api/events/` - Create new event
- `PUT /api/events/{id}/` - Update event
- `DELETE /api/events/{id}/` - Delete event

## 🎯 Usage

1. **Login**: Navigate to `http://localhost:3000/login` and login with your superuser credentials
2. **View Events**: After login, you'll see all events on the home page
3. **Add Event**: Click the "Add Event" button to create a new event
4. **Edit Event**: Click on an event card and use the "Edit" button
5. **Delete Event**: Click on an event card and use the "Delete" button
6. **Search**: Use the search bar to find events by title or venue
7. **Filter**: Filter events by "All", "Upcoming", or "Past"

## 🏗️ Project Structure

```
event-management/
├── backend/                # Django backend
│   ├── backend/           # Project settings
│   ├── events/            # Events app
│   │   ├── models.py      # Event model
│   │   ├── serializers.py # DRF serializers
│   │   └── views.py       # API views
│   ├── manage.py
│   └── requirements.txt
├── frontend/              # Next.js frontend
│   ├── src/
│   │   └── app/
│   │       ├── components/    # React components
│   │       ├── services/      # API & Auth services
│   │       ├── login/         # Login page
│   │       └── events/[id]/   # Event details page
│   ├── package.json
│   └── README.md
└── README.md
```

## 🔧 Technologies Used

### Backend

- Django 5.0+
- Django REST Framework
- PostgreSQL
- JWT Authentication (djangorestframework-simplejwt)
- CORS Headers (django-cors-headers)

### Frontend

- Next.js 16+
- React 19+
- Tailwind CSS 4+
- Lucide React (icons)
- Framer Motion (animations)

## 🐛 Troubleshooting

### Backend Issues

**Database Connection Error**

- Ensure PostgreSQL is running
- Check database credentials in `settings.py`
- Verify database exists

**CORS Errors**

- Check `CORS_ALLOW_ALL_ORIGINS` in `settings.py`
- For production, configure specific origins

### Frontend Issues

**Authentication Errors**

- Clear localStorage and login again
- Check if backend server is running
- Verify API endpoints in `services/api.js` and `services/auth.js`

**Build Errors**

- Delete `node_modules` and `.next` folders
- Run `npm install` again
- Clear npm cache: `npm cache clean --force`

## 📝 Environment Variables (Optional)

Create `.env` files for better configuration:

### Backend `.env`

```env
DEBUG=True
SECRET_KEY=your-secret-key
DB_NAME=eventdb
DB_USER=eventuser
DB_PASSWORD=Abubakkar@2004
DB_HOST=localhost
DB_PORT=5432
```

### Frontend `.env.local`

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api
```

## 📄 License

This project is created for educational purposes.

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For any questions or issues, please open an issue in the repository.
