# MySQL Database Setup Guide for VidChat

This guide will help you set up the MySQL database for the VidChat application.

## Prerequisites

- MySQL Server 5.7 or higher installed on your system
- MySQL running on localhost (default port 3306)

## Installation

### Windows

**Download MySQL:**
1. Visit: https://dev.mysql.com/downloads/installer/
2. Download MySQL Installer for Windows
3. Run the installer and follow the setup wizard
4. Choose "Developer Default" setup type
5. Set a root password (remember this!)

**Verify Installation:**
```powershell
mysql --version
```

## Database Setup

### Method 1: Using MySQL Command Line

1. **Open MySQL Command Line Client** (or PowerShell/CMD):

```powershell
mysql -u root -p
```

Enter your root password when prompted.

2. **Create the Database:**

```sql
CREATE DATABASE vidchat_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

3. **Create a Dedicated User (Recommended for Production):**

```sql
CREATE USER 'vidchat_user'@'localhost' IDENTIFIED BY 'YourStrongPassword123!';
GRANT ALL PRIVILEGES ON vidchat_db.* TO 'vidchat_user'@'localhost';
FLUSH PRIVILEGES;
```

4. **Verify Database Creation:**

```sql
SHOW DATABASES;
USE vidchat_db;
SHOW TABLES;
EXIT;
```

### Method 2: Using MySQL Workbench (GUI)

1. **Open MySQL Workbench**

2. **Connect to MySQL Server:**
   - Click on your local MySQL connection
   - Enter your root password

3. **Create New Schema:**
   - Click the "Create New Schema" icon (cylinder with +)
   - Name: `vidchat_db`
   - Charset: `utf8mb4`
   - Collation: `utf8mb4_unicode_ci`
   - Click "Apply"

4. **Create User (Optional):**
   - Go to Server → Users and Privileges
   - Click "Add Account"
   - Login Name: `vidchat_user`
   - Password: Your secure password
   - Under "Schema Privileges" → Add Entry
   - Select `vidchat_db` and grant all privileges

## Configure Django Settings

1. **Update Database Settings:**

Edit `vidchat/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'vidchat_db',
        'USER': 'root',  # or 'vidchat_user' if you created one
        'PASSWORD': 'YourMySQLPassword',  # IMPORTANT: Update this!
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
            'charset': 'utf8mb4',
        },
    }
}
```

## Run Django Migrations

After database setup and configuration:

```powershell
# Make sure you're in the project directory
cd c:\Users\coder\OneDrive\Documents\py_projects\VideChat

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

You should see output like:
```
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying accounts.0001_initial... OK
  Applying chat.0001_initial... OK
  Applying videocall.0001_initial... OK
  ...
```

## Verify Database Tables

### Using MySQL Command Line:

```sql
mysql -u root -p
USE vidchat_db;
SHOW TABLES;
```

You should see tables like:
- `accounts_profile`
- `chat_chatroom`
- `chat_message`
- `videocall_videocall`
- `auth_user`
- etc.

### Using MySQL Workbench:

1. Connect to your server
2. Expand "Schemas" → `vidchat_db` → "Tables"
3. You should see all Django tables

## Common Issues & Solutions

### Issue 1: "Access denied for user"

**Solution:**
```sql
-- Reset root password
ALTER USER 'root'@'localhost' IDENTIFIED BY 'NewPassword';
FLUSH PRIVILEGES;
```

### Issue 2: "Can't connect to MySQL server"

**Solutions:**
1. Check if MySQL is running:
   ```powershell
   # Windows
   Get-Service MySQL80  # or your MySQL service name
   
   # Start if stopped
   Start-Service MySQL80
   ```

2. Check MySQL port:
   ```sql
   SHOW VARIABLES LIKE 'port';
   ```

### Issue 3: "Unknown database 'vidchat_db'"

**Solution:**
Database wasn't created. Follow "Create the Database" steps above.

### Issue 4: Character set issues

**Solution:**
```sql
ALTER DATABASE vidchat_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### Issue 5: "No module named 'MySQLdb'"

**Solution:**
```powershell
pip install mysqlclient
```

## Database Backup & Restore

### Backup Database:

```powershell
mysqldump -u root -p vidchat_db > vidchat_backup.sql
```

### Restore Database:

```powershell
mysql -u root -p vidchat_db < vidchat_backup.sql
```

## Testing Database Connection

Run this Python script to test:

```python
import MySQLdb

try:
    conn = MySQLdb.connect(
        host="localhost",
        user="root",
        passwd="your_password",
        db="vidchat_db"
    )
    print("✓ Database connection successful!")
    conn.close()
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

Or use Django shell:

```powershell
python manage.py shell
```

```python
from django.db import connection
cursor = connection.cursor()
print("✓ Database connected successfully!")
```

## Security Best Practices

1. **Never use root in production**
   - Create dedicated database user with limited privileges

2. **Use strong passwords**
   - Minimum 12 characters
   - Mix of letters, numbers, symbols

3. **Restrict remote access**
   ```sql
   -- Only allow localhost
   CREATE USER 'vidchat_user'@'localhost' IDENTIFIED BY 'password';
   ```

4. **Use environment variables**
   - Don't hardcode passwords in settings.py
   - Use python-decouple or django-environ

5. **Regular backups**
   - Automate daily backups
   - Store backups securely

## Next Steps

After successful database setup:

1. ✅ Create superuser: `python manage.py createsuperuser`
2. ✅ Run development server: `python manage.py runserver`
3. ✅ Access admin panel: `http://localhost:8000/admin/`
4. ✅ Create test users and start chatting!

## Additional Resources

- [MySQL Documentation](https://dev.mysql.com/doc/)
- [Django Database Setup](https://docs.djangoproject.com/en/stable/ref/databases/)
- [MySQL Workbench Guide](https://dev.mysql.com/doc/workbench/en/)

---

**Need Help?** Check the troubleshooting section or refer to the main README.md
