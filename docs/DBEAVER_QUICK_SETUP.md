# ⚡ DBeaver Quick Setup (5 Minutes)

A quick visual guide to connect SQLite to DBeaver.

---

## 🚀 Quick Start (3 Steps)

### Step 1: Open Database Connection Dialog

```
Database Menu → New Database Connection
OR
Right-click → New Database Connection
OR
Keyboard: Cmd+Shift+N (Mac) / Ctrl+Shift+N (Windows)
```

### Step 2: Select SQLite

```
Search for "SQLite"
↓
Click SQLite
↓
Click "Next"
```

### Step 3: Choose Database File

```
Connection Name: Study Bud
Database File: /Users/basudev8/projects/studybud-app/db.sqlite3
↓
Click "Test Connection"
↓
Should show: ✓ Connection successful
↓
Click "Finish"
```

**Done!** ✅

---

## 📊 Database File Location

Your SQLite database is here:

```
/Users/basudev8/projects/studybud-app/db.sqlite3
```

**You'll need this path for DBeaver connection.**

---

## 🗺️ What You'll See After Connection

```
Study Bud (Your Connection)
├── Tables
│   ├── auth_group
│   ├── auth_permission
│   ├── auth_user
│   ├── base_message          ← Chat messages
│   ├── base_room             ← Study rooms
│   ├── base_room_participants ← Room members
│   ├── base_topic            ← Topics
│   ├── base_user             ← Users
│   └── ...more Django tables...
├── Views
└── Indexes
```

---

## 🎯 First Things to Do

### 1. View Users
- Double-click `base_user`
- See all user accounts

### 2. View Rooms
- Double-click `base_room`
- See all study rooms

### 3. View Messages
- Double-click `base_message`
- See all chat messages

### 4. View Topics
- Double-click `base_topic`
- See all topics

---

## 💡 Useful SQL Queries

### Copy-Paste These into SQL Editor

**Show All Users:**
```sql
SELECT id, email, username, name FROM base_user;
```

**Show All Rooms:**
```sql
SELECT id, name, topic_id FROM base_room;
```

**Show All Messages:**
```sql
SELECT id, body FROM base_message LIMIT 10;
```

**How to Run SQL:**
1. Right-click connection → SQL Editor → New SQL Script
2. Paste query
3. Press Ctrl+Enter (Windows) or Cmd+Enter (Mac)

---

## 🐛 If Connection Fails

### Error: "File not found"
```bash
# Check file exists
ls /Users/basudev8/projects/studybud-app/db.sqlite3

# If not found, create it
cd /Users/basudev8/projects/studybud-app
python manage.py migrate
```

### Error: "Database is locked"
```bash
# Stop Django server first
# Then close any other DBeaver connections
# Wait 5 seconds
# Try connecting again
```

### Error: "Cannot read database"
```bash
# Check file permissions
ls -la /Users/basudev8/projects/studybud-app/db.sqlite3

# Fix permissions if needed
chmod 644 /Users/basudev8/projects/studybud-app/db.sqlite3
```

---

## 🎓 Key Tables Explained

### `base_user` - User Accounts
```
id       | email              | username | name
---------|------------------|----------|----------
1        | basudev@email.com | basudev  | Basudev Singh
2        | admin@studybud... | admin    | Admin User
```

### `base_room` - Study Rooms
```
id | name            | topic_id | host_id | created
---|-----------------|----------|---------|----------
1  | Learn Python    | 1        | 1       | 2024-12-26...
2  | Django Mastery  | 2        | 2       | 2024-12-26...
```

### `base_message` - Chat Messages
```
id | body                      | user_id | room_id | created
---|--------------------------|---------|---------|----------
1  | Great learning session!   | 1       | 1       | 2024-12-26...
2  | Anyone wants to study?    | 2       | 2       | 2024-12-26...
```

### `base_topic` - Topics
```
id | name
---|----------
1  | Python
2  | Django
3  | JavaScript
```

---

## 📋 DBeaver Features at a Glance

| Feature | How To | Shortcut |
|---------|--------|----------|
| New Query | Right-click → SQL Editor | Ctrl+Alt+N |
| Run Query | Press button or | Ctrl+Enter |
| View Table | Double-click table | - |
| Filter Data | Click filter icon | - |
| Export Data | Right-click → Export | - |
| Table Structure | Right-click → View Structure | - |
| Refresh | Press button | F5 |

---

## ✅ Verification Checklist

After connecting, verify:

- [x] Can see `base_user` table
- [x] Can see `base_room` table
- [x] Can see `base_message` table
- [x] Can see `base_topic` table
- [x] Can double-click table to view data
- [x] Can run SQL queries

---

## 🔍 Example: Finding Data

### Task: Find all rooms
```sql
SELECT id, name, topic_id FROM base_room;
```

### Task: Find all messages in room 1
```sql
SELECT * FROM base_message WHERE room_id = 1;
```

### Task: Find user with ID 1
```sql
SELECT * FROM base_user WHERE id = 1;
```

### Task: Count total messages
```sql
SELECT COUNT(*) as total_messages FROM base_message;
```

---

## 🚀 Next Steps

1. ✅ Connect to database
2. ✅ Explore tables
3. ✅ Run SQL queries
4. ✅ Export data if needed
5. ✅ Refer to [DBEAVER_SETUP.md](DBEAVER_SETUP.md) for advanced topics

---

## 📞 Still Stuck?

- **File location**: `/Users/basudev8/projects/studybud-app/db.sqlite3`
- **Check permissions**: `ls -la db.sqlite3`
- **Restart DBeaver**: Close and reopen
- **Stop Django server**: Makes database accessible
- **More help**: See [DBEAVER_SETUP.md](DBEAVER_SETUP.md)

---

**🎉 That's it! You're ready to explore your database!**
