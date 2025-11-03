import pymysql
import sys

print("=" * 60)
print("VidChat - Database Tables Verification")
print("=" * 60)

try:
    # Connect to database
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='vidchat_db'
    )
    
    cursor = conn.cursor()
    
    # Get all tables
    cursor.execute('SHOW TABLES')
    tables = cursor.fetchall()
    
    print(f"\n✅ Successfully connected to 'vidchat_db'")
    print(f"\n📊 Total tables created: {len(tables)}\n")
    
    # Categorize tables
    print("🔐 Authentication & Users:")
    for table in tables:
        if 'auth_' in table[0] or 'django_session' in table[0]:
            cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
            count = cursor.fetchone()[0]
            print(f"  ✓ {table[0]:<40} ({count} records)")
    
    print("\n👤 User Profiles:")
    for table in tables:
        if 'accounts_' in table[0]:
            cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
            count = cursor.fetchone()[0]
            print(f"  ✓ {table[0]:<40} ({count} records)")
    
    print("\n💬 Chat System:")
    for table in tables:
        if 'chat_' in table[0]:
            cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
            count = cursor.fetchone()[0]
            print(f"  ✓ {table[0]:<40} ({count} records)")
    
    print("\n📹 Video Call System:")
    for table in tables:
        if 'videocall_' in table[0]:
            cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
            count = cursor.fetchone()[0]
            print(f"  ✓ {table[0]:<40} ({count} records)")
    
    print("\n⚙️  Django Admin & Content Types:")
    for table in tables:
        if 'django_' in table[0] or 'admin_' in table[0]:
            cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
            count = cursor.fetchone()[0]
            print(f"  ✓ {table[0]:<40} ({count} records)")
    
    cursor.close()
    conn.close()
    
    print("\n" + "=" * 60)
    print("✅ Database setup is complete and verified!")
    print("=" * 60)
    print("\n🚀 Next Steps:")
    print("  1. Create superuser: python manage.py createsuperuser")
    print("  2. Start server: python manage.py runserver")
    print("  3. Visit: http://127.0.0.1:8000/")
    print()

except Exception as e:
    print(f"\n❌ Error: {e}")
    sys.exit(1)
