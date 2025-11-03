# VidChat - Django Chat & Video Call Application

A WhatsApp-like real-time chat and video calling application built with Django, Channels, WebRTC, and Tailwind CSS.

## Features

✅ **User Authentication**
- User registration and login
- User profiles with avatars
- Online/offline status tracking

✅ **Real-Time Chat**
- One-on-one messaging
- WebSocket-based real-time communication
- Message history
- Read receipts
- File attachments support

✅ **Video Calling**
- WebRTC-based video calls
- Audio/video toggle controls
- Call history tracking
- Accept/reject incoming calls
- Real-time signaling server

✅ **Modern UI**
- Responsive design with Tailwind CSS
- WhatsApp-inspired interface
- Mobile-friendly layout
- Clean and intuitive navigation

## Technology Stack

- **Backend**: Django 5.2.7
- **Real-Time**: Django Channels
- **Database**: MySQL
- **WebSockets**: Channels with Redis (or InMemory for development)
- **Frontend**: Tailwind CSS
- **Video**: WebRTC
- **Authentication**: Django Auth System

## Project Structure

```
VideChat/
├── accounts/           # User authentication and profiles
├── chat/              # Chat functionality
├── videocall/         # Video calling features
├── theme/             # Tailwind CSS theme
├── vidchat/           # Main project settings
├── templates/         # Global templates
├── static/            # Static files
├── media/             # User uploads
└── manage.py
```

## Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.10 or higher
- MySQL Server 5.7 or higher
- Node.js and npm (for Tailwind CSS)
- pip (Python package manager)

## Installation & Setup

### 1. Clone or Navigate to the Project

```powershell
cd c:\Users\coder\OneDrive\Documents\py_projects\VideChat
```

### 2. Python Virtual Environment

The virtual environment is already configured at `.venv/`

To activate it manually:
```powershell
.venv\Scripts\Activate.ps1
```

### 3. MySQL Database Setup

**Option A: Using MySQL Command Line**

```sql
mysql -u root -p

CREATE DATABASE vidchat_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'vidchat_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON vidchat_db.* TO 'vidchat_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

**Option B: Using MySQL Workbench**

1. Open MySQL Workbench
2. Create a new schema named `vidchat_db`
3. Set character set to `utf8mb4`

### 4. Update Database Configuration

Edit `vidchat/settings.py` and update the MySQL password:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'vidchat_db',
        'USER': 'root',  # or 'vidchat_user'
        'PASSWORD': 'your_mysql_password',  # UPDATE THIS
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 5. Install Tailwind CSS Dependencies

```powershell
cd theme\static_src
npm install
cd ..\..
```

### 6. Run Database Migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser (Admin)

```powershell
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 8. Create Media Directories

```powershell
mkdir media\avatars -Force
```

### 9. Build Tailwind CSS

In a separate terminal window:

```powershell
cd theme\static_src
npm run dev
```

This will watch for changes and rebuild CSS automatically.

## Running the Application

### Development Server

```powershell
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

### For Production with ASGI (Channels)

```powershell
daphne -b 0.0.0.0 -p 8000 vidchat.asgi:application
```

## Usage Guide

### 1. Register/Login
- Navigate to `/accounts/login/` or `/accounts/register/`
- Create a new account or login with existing credentials

### 2. Start Chatting
- Click "New Chat" or browse users
- Select a user to start a conversation
- Messages are sent in real-time via WebSockets

### 3. Video Calling
- Click the video icon in any chat
- Accept or reject incoming calls
- Use controls to toggle audio/video or end the call

### 4. Profile Management
- Click on your username in the navbar
- Edit profile to add avatar, bio, and phone number

## API Endpoints

### Authentication
- `/accounts/login/` - User login
- `/accounts/register/` - User registration
- `/accounts/logout/` - User logout
- `/accounts/profile/` - View profile
- `/accounts/profile/edit/` - Edit profile

### Chat
- `/chat/` - Chat list
- `/chat/room/<room_id>/` - Chat room
- `/chat/new/` - Start new chat
- `/chat/users/` - Browse users

### Video Calls
- `/videocall/call/<username>/` - Initiate call
- `/videocall/room/<room_id>/` - Video call room
- `/videocall/history/` - Call history

### WebSocket Endpoints
- `ws://localhost:8000/ws/chat/<room_id>/` - Chat WebSocket
- `ws://localhost:8000/ws/videocall/<room_id>/` - Video call signaling

## Admin Panel

Access the Django admin panel at: `http://127.0.0.1:8000/admin/`

Manage:
- Users and Profiles
- Chat Rooms and Messages
- Video Call History

## Configuration Options

### Channel Layers (for Production)

For production, use Redis instead of InMemory:

1. Install Redis:
```powershell
pip install channels-redis
```

2. Update `settings.py`:
```python
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            "hosts": [('127.0.0.1', 6379)],
        },
    },
}
```

### STUN/TURN Servers

For production video calls, configure TURN servers in `videocall/templates/videocall/room.html`:

```javascript
const configuration = {
    iceServers: [
        { urls: 'stun:stun.l.google.com:19302' },
        { 
            urls: 'turn:your-turn-server.com:3478',
            username: 'username',
            credential: 'password'
        }
    ]
};
```

## Troubleshooting

### MySQL Connection Error
- Ensure MySQL server is running
- Check database credentials in settings.py
- Verify database exists: `SHOW DATABASES;`

### WebSocket Connection Failed
- Ensure Daphne is running (not just `runserver`)
- Check firewall settings
- Verify ASGI configuration in `asgi.py`

### Tailwind CSS Not Loading
- Run `npm install` in `theme/static_src/`
- Ensure `npm run dev` is running
- Clear browser cache

### Video Call Not Working
- Allow camera/microphone permissions in browser
- Check WebSocket connection in browser console
- Verify STUN server accessibility

## Security Notes

⚠️ **Before deploying to production:**

1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS`
4. Use environment variables for sensitive data
5. Set up HTTPS/WSS
6. Configure proper CORS settings
7. Use strong database passwords
8. Set up proper TURN servers for video calls

## File Upload Limits

Edit `vidchat/settings.py` to change upload limits:

```python
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
```

## Testing

Create test users for development:

```powershell
python manage.py shell
```

```python
from django.contrib.auth.models import User

User.objects.create_user('alice', 'alice@example.com', 'password123')
User.objects.create_user('bob', 'bob@example.com', 'password123')
```

## Development Tips

- Use Chrome DevTools for WebRTC debugging
- Monitor WebSocket connections in Network tab
- Check Django logs for backend errors
- Use MySQL Workbench to inspect database

## Contributing

Feel free to fork this project and submit pull requests!

## License

This project is open-source and available for educational purposes.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review Django and Channels documentation
3. Check browser console for frontend errors

---

**Happy Chatting! 🎉**
