import pymysql
import sys

print("=" * 50)
print("MySQL Database Setup for VidChat")
print("=" * 50)
print()

# MySQL connection details
HOST = 'localhost'
USER = 'root'
DATABASE = 'vidchat_db'

# Get password from user
print(f"Connecting to MySQL at {HOST}...")
PASSWORD = input("Enter your MySQL root password (or press Enter if no password): ")

try:
    # Connect to MySQL server (without specifying database)
    print("\nConnecting to MySQL server...")
    connection = pymysql.connect(
        host=HOST,
        user=USER,
        password=PASSWORD
    )
    
    cursor = connection.cursor()
    
    # Check if database exists
    cursor.execute("SHOW DATABASES LIKE %s", (DATABASE,))
    db_exists = cursor.fetchone()
    
    if db_exists:
        print(f"\n✓ Database '{DATABASE}' already exists!")
        
        # Ask if user wants to drop and recreate
        response = input(f"\nDo you want to drop and recreate '{DATABASE}'? (yes/no): ")
        if response.lower() in ['yes', 'y']:
            print(f"\nDropping database '{DATABASE}'...")
            cursor.execute(f"DROP DATABASE {DATABASE}")
            print("✓ Database dropped successfully")
        else:
            print("\nKeeping existing database.")
            cursor.close()
            connection.close()
            sys.exit(0)
    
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
    
    print("\nAvailable databases:")
    for db in databases:
        marker = " ← NEW" if db[0] == DATABASE else ""
        print(f"  - {db[0]}{marker}")
    
    cursor.close()
    connection.close()
    
    print("\n" + "=" * 50)
    print("✅ MySQL Setup Complete!")
    print("=" * 50)
    print("\nNext steps:")
    print("1. Update your MySQL password in vidchat/settings.py")
    print("2. Run: python manage.py migrate")
    print("3. Run: python manage.py createsuperuser")
    print("4. Run: python manage.py runserver")
    print()

except pymysql.err.OperationalError as e:
    print(f"\n❌ Error connecting to MySQL: {e}")
    print("\nTroubleshooting:")
    print("1. Make sure MySQL server is running")
    print("2. Check if the password is correct")
    print("3. Verify MySQL is installed and accessible")
    sys.exit(1)

except Exception as e:
    print(f"\n❌ Unexpected error: {e}")
    sys.exit(1)
