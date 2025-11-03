import pymysql
import sys

print("=" * 50)
print("MySQL Database Setup for VidChat - Auto Mode")
print("=" * 50)
print()

# MySQL connection details
HOST = 'localhost'
USER = 'root'
DATABASE = 'vidchat_db'
PASSWORD = ''  # Try with empty password first

try:
    # Connect to MySQL server (without specifying database)
    print(f"Connecting to MySQL server at {HOST} as {USER}...")
    connection = pymysql.connect(
        host=HOST,
        user=USER,
        password=PASSWORD
    )
    
    cursor = connection.cursor()
    
    print("✓ Connected to MySQL successfully!")
    
    # Check if database exists
    cursor.execute("SHOW DATABASES LIKE %s", (DATABASE,))
    db_exists = cursor.fetchone()
    
    if db_exists:
        print(f"\n✓ Database '{DATABASE}' already exists!")
    else:
        # Create database
        print(f"\nCreating database '{DATABASE}'...")
        cursor.execute(
            f"CREATE DATABASE {DATABASE} "
            "CHARACTER SET utf8mb4 "
            "COLLATE utf8mb4_unicode_ci"
        )
        print(f"✓ Database '{DATABASE}' created successfully!")
    
    # Show databases to confirm
    cursor.execute("SHOW DATABASES")
    databases = cursor.fetchall()
    
    print("\n📊 Available databases:")
    for db in databases:
        marker = " ← TARGET" if db[0] == DATABASE else ""
        print(f"  - {db[0]}{marker}")
    
    cursor.close()
    connection.close()
    
    print("\n" + "=" * 50)
    print("✅ MySQL Database Setup Complete!")
    print("=" * 50)
    print(f"\n✓ Database '{DATABASE}' is ready")
    print(f"✓ Connection: {HOST}:3306")
    print(f"✓ User: {USER}")
    print()
    print("Next steps:")
    print("1. Run migrations: python manage.py makemigrations")
    print("2. Apply migrations: python manage.py migrate")
    print("3. Create admin user: python manage.py createsuperuser")
    print("4. Start server: python manage.py runserver")
    print()

except pymysql.err.OperationalError as e:
    error_code = e.args[0]
    if error_code == 1045:  # Access denied
        print(f"\n❌ Access denied. Your MySQL root account requires a password.")
        print("\nPlease run the interactive version:")
        print("  python setup_mysql_db.py")
        print("\nOr manually create the database:")
        print(f"  mysql -u root -p")
        print(f"  CREATE DATABASE {DATABASE} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
    elif error_code == 2003:  # Can't connect
        print(f"\n❌ Cannot connect to MySQL server at {HOST}")
        print("\nTroubleshooting:")
        print("1. Make sure MySQL server is running:")
        print("   - Windows: Check Services for MySQL")
        print("   - Or start it: net start MySQL80")
        print("2. Verify MySQL is installed")
        print("3. Check if MySQL is listening on port 3306")
    else:
        print(f"\n❌ MySQL Error: {e}")
    sys.exit(1)

except Exception as e:
    print(f"\n❌ Unexpected error: {e}")
    sys.exit(1)
