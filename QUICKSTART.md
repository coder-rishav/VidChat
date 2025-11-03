# 🚀 Quick Start Guide - VidChat

Get VidChat up and running in just a few minutes!

## Prerequisites Checklist

- [ ] Python 3.10+ installed
- [ ] MySQL Server installed and running
- [ ] Node.js and npm installed (for Tailwind CSS)
- [ ] Git (optional, for version control)

## Step-by-Step Setup

### 1️⃣ Set Up MySQL Database (5 minutes)

Open MySQL Command Line or Workbench:

```sql
CREATE DATABASE vidchat_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

**Note:** See `DATABASE_SETUP.md` for detailed MySQL setup instructions.

### 2️⃣ Configure Database Password (1 minute)

Edit `vidchat/settings.py` line ~100:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'vidchat_db',
        'USER': 'root',
        'PASSWORD': 'YOUR_MYSQL_PASSWORD_HERE',  # ⚠️ UPDATE THIS!
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 3️⃣ Activate Virtual Environment (1 minute)

```powershell
# PowerShell
.\.venv\Scripts\Activate.ps1

# You should see (.venv) in your terminal
```

### 4️⃣ Run Database Migrations (2 minutes)

```powershell
python manage.py makemigrations
python manage.py migrate
```

Expected output: "Applying migrations... OK"

### 5️⃣ Create Admin User (1 minute)

```powershell
python manage.py createsuperuser
```

Enter:
- Username: `admin` (or your choice)
- Email: your@email.com (optional)
- Password: (strong password)

### 6️⃣ Install Tailwind Dependencies (2 minutes)

**Open a new terminal window:**

```powershell
cd theme\static_src
npm install
npm run dev
```

Keep this terminal open - it will watch for CSS changes.

### 7️⃣ Start Django Server (1 minute)

**In your original terminal:**

```powershell
python manage.py runserver
```

### 8️⃣ Access the Application 🎉

Open your browser and visit:

```
http://127.0.0.1:8000/
```

You'll be redirected to login page.

## First Time Usage

### Create Your First Users

1. **Register accounts:**
   - Visit: `http://127.0.0.1:8000/accounts/register/`
   - Create 2-3 test accounts to chat with

2. **Or use Django shell:**
   ```powershell
   python manage.py shell
   ```
   
   ```python
   from django.contrib.auth.models import User
   User.objects.create_user('alice', 'alice@test.com', 'password123')
   User.objects.create_user('bob', 'bob@test.com', 'password123')
   ```

### Start Chatting

1. **Login** with first user
2. Click **"New Chat"** or browse users
3. Select a user to start messaging
4. Messages appear instantly! ⚡

### Try Video Calling

1. Open chat with a user
2. Click **"Video Call"** button
3. Open another browser/incognito window
4. Login as the other user
5. Accept the incoming call
6. Enjoy video chat! 📹

## Quick Commands Reference

```powershell
# Start development server
python manage.py runserver

# Start Tailwind CSS watcher
cd theme\static_src && npm run dev

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Access Django shell
python manage.py shell

# Collect static files
python manage.py collectstatic
```

## Access Points

| Page | URL | Description |
|------|-----|-------------|
| Home | `http://127.0.0.1:8000/` | Redirects to chats |
| Login | `/accounts/login/` | User login |
| Register | `/accounts/register/` | New user signup |
| Chats | `/chat/` | All conversations |
| Users | `/chat/users/` | Browse all users |
| Profile | `/accounts/profile/` | Your profile |
| Admin | `/admin/` | Django admin panel |

## Common Issues (Quick Fixes)

### ❌ "Can't connect to database"
```powershell
# Check if MySQL is running
Get-Service MySQL80
Start-Service MySQL80
```

### ❌ "ModuleNotFoundError: MySQLdb"
```powershell
pip install mysqlclient
```

### ❌ "Tailwind CSS not loading"
```powershell
cd theme\static_src
npm install
npm run dev
```

### ❌ "WebSocket connection failed"
```powershell
# Use Daphne instead of runserver
pip install daphne
daphne -b 127.0.0.1 -p 8000 vidchat.asgi:application
```

### ❌ "Video call not working"
- Allow camera/microphone permissions in browser
- Use Chrome or Firefox (best WebRTC support)
- Check browser console for errors (F12)

## Development Tips

### Two Terminals Setup

**Terminal 1 - Django:**
```powershell
.\.venv\Scripts\Activate.ps1
python manage.py runserver
```

**Terminal 2 - Tailwind:**
```powershell
cd theme\static_src
npm run dev
```

### Testing Locally

1. Use multiple browsers (Chrome, Firefox, Edge)
2. Or use incognito/private windows
3. Create multiple test users
4. Test chat and video features

## Production Checklist

Before deploying to production:

- [ ] Change `SECRET_KEY` in settings.py
- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use Redis for Channel Layers
- [ ] Set up HTTPS/WSS
- [ ] Use environment variables for secrets
- [ ] Set up proper TURN server for video
- [ ] Configure database backups
- [ ] Set up monitoring/logging

## Next Steps

✅ Customize the UI (edit templates in `templates/` and app folders)
✅ Add more features (group chats, file sharing, etc.)
✅ Deploy to production (Heroku, DigitalOcean, AWS, etc.)
✅ Read full documentation in `README.md`

## Need More Help?

- 📖 Read `README.md` for detailed documentation
- 🗄️ Check `DATABASE_SETUP.md` for MySQL help
- 🔍 Search for error messages in Django docs
- 💬 Check browser console (F12) for JavaScript errors

---

**🎉 You're all set! Start building amazing chat experiences!**

For questions or issues, refer to the full README.md or troubleshooting guide.
