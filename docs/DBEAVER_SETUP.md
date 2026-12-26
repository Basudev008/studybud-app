# 🗄️ Connect SQLite Database to DBeaver

This guide shows you how to connect to the Study Bud SQLite database using DBeaver.

---

## 📋 Prerequisites

- DBeaver installed ([Download here](https://dbeaver.io/download/))
- Study Bud project cloned locally
- SQLite database file: `db.sqlite3`

---

## 🔗 Connection Steps

### Step 1: Launch DBeaver

1. Open DBeaver on your machine
2. The Database menu should appear in the top menu bar

### Step 2: Create New Database Connection

**Option A: Using Menu**
```
Menu → Database → New Database Connection
```

**Option B: Using Right-Click**
1. In the left panel, right-click on "Database" or "Connections"
2. Select "New Database Connection"

**Option C: Using Keyboard**
```
Press Ctrl+Shift+N (Windows) or Cmd+Shift+N (Mac)
```

### Step 3: Select SQLite Driver

1. A dialog box will appear asking you to select a database type
2. Search for and select **SQLite**
3. Click **Next**

---

## ⚙️ Configure SQLite Connection

### In the Connection Settings Dialog:

1. **Connection Name** (Optional)
   - Enter: `Study Bud` or `StudyBud DB`

2. **Database File**
   - Click the folder icon 📁
   - Navigate to your project: `/Users/basudev8/projects/studybud-app/`
   - Select: `db.sqlite3`
   - Click **Open**

3. **Connection Settings**
   - **Host**: `localhost`
   - **Port**: (Leave empty for SQLite)
   - **Database**: (Will auto-populate with your selected file)

---

## 🧪 Test Connection

1. Click the **Test Connection** button
2. A dialog should appear saying:
   ```
   ✓ Client version
   ✓ Connection successful
   ```
3. Click **OK**
4. Click **Finish** to save the connection

---

## 📊 View Database Data

### After Connection is Created:

1. In the **Database Navigator** (left panel), expand your connection
2. You'll see the structure:
   ```
   Study Bud
   ├── Tables
   │   ├── auth_group
   │   ├── auth_permission
   │   ├── auth_user
   │   ├── base_message
   │   ├── base_room
   │   ├── base_topic
   │   ├── base_user
   │   └── ...more tables...
   │
   ├── Views
   └── Indexes
   ```

### Study Bud Tables

**Key Tables:**
- `base_user` - User accounts
- `base_room` - Study rooms
- `base_message` - Messages in rooms
- `base_topic` - Room topics
- `base_room_participants` - Room participants (many-to-many)

### View Table Data

1. **Expand** `Tables` in the navigator
2. **Double-click** on a table (e.g., `base_room`)
3. The data will appear in a grid view in the main panel
4. You can:
   - Sort by clicking column headers
   - Filter using the filter icon
   - Search using Ctrl+F
   - Edit data directly (if permissions allow)

---

## 🎯 Common Queries

### To Run SQL Queries:

1. Right-click on the connection
2. Select **SQL Editor** → **New SQL Script**
3. Enter your query and press **Ctrl+Enter** (Windows) or **Cmd+Enter** (Mac)

### Useful Queries:

**List all users:**
```sql
SELECT id, email, username, name FROM base_user;
```

**List all rooms:**
```sql
SELECT id, name, topic_id, host_id, created FROM base_room;
```

**List all messages:**
```sql
SELECT id, body, user_id, room_id, created FROM base_message;
```

**Count rooms by topic:**
```sql
SELECT topic_id, COUNT(*) as room_count FROM base_room GROUP BY topic_id;
```

**Find messages in a specific room:**
```sql
SELECT * FROM base_message WHERE room_id = 1 ORDER BY created DESC;
```

**Find all rooms created by a user:**
```sql
SELECT * FROM base_room WHERE host_id = 1;
```

**Show database schema:**
```sql
SELECT name FROM sqlite_master WHERE type='table';
```

---

## 📌 Database Structure

### Users Table (`base_user`)

| Column | Type | Purpose |
|--------|------|---------|
| id | INTEGER | Primary key |
| email | TEXT | User email (unique) |
| username | TEXT | Username |
| name | TEXT | Full name |
| bio | TEXT | User biography |
| avatar | TEXT | Avatar image path |
| password | TEXT | Hashed password |
| is_active | BOOLEAN | Account active status |
| is_staff | BOOLEAN | Is admin/staff |
| is_superuser | BOOLEAN | Is superuser |

### Rooms Table (`base_room`)

| Column | Type | Purpose |
|--------|------|---------|
| id | INTEGER | Primary key |
| name | TEXT | Room name |
| description | TEXT | Room description |
| host_id | INTEGER | Room creator (FK to user) |
| topic_id | INTEGER | Room topic (FK to topic) |
| created | TIMESTAMP | Creation date |
| updated | TIMESTAMP | Last update date |

### Messages Table (`base_message`)

| Column | Type | Purpose |
|--------|------|---------|
| id | INTEGER | Primary key |
| body | TEXT | Message content |
| user_id | INTEGER | Message author (FK to user) |
| room_id | INTEGER | Room (FK to room) |
| created | TIMESTAMP | Creation date |
| updated | TIMESTAMP | Last update date |

### Topics Table (`base_topic`)

| Column | Type | Purpose |
|--------|------|---------|
| id | INTEGER | Primary key |
| name | TEXT | Topic name (unique) |

---

## 🔍 Data Exploration Tips

### View Table Structure

1. Right-click on a table
2. Select **View Table Structure**
3. See all columns, types, and constraints

### Export Data

1. Right-click on a table
2. Select **Export Data**
3. Choose format: CSV, JSON, SQL, etc.

### Generate Test Data

1. Use the SQL Editor to insert test records
2. Example:
```sql
INSERT INTO base_topic (name) VALUES ('Python');
INSERT INTO base_topic (name) VALUES ('Django');
INSERT INTO base_room (name, description, host_id, topic_id) 
VALUES ('Learn Python', 'Beginner Python class', 1, 1);
```

### View Relationships

1. Right-click on a table
2. Select **View Table Relationships**
3. See foreign key connections visually

---

## 🛠️ Advanced Features

### Database Properties

Right-click on connection → **Properties**:
- View SQLite version
- File location
- Modification date
- File size

### Backup Database

1. Right-click on connection
2. Select **Tools** → **Backup Database**
3. Choose backup location

### Run Multiple Scripts

1. Open SQL Editor
2. Write multiple queries separated by semicolons
3. Select all (Ctrl+A)
4. Execute (Ctrl+Enter)

### Create New Table

```sql
CREATE TABLE example (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🔐 Security Notes

### DBeaver with SQLite

- SQLite is file-based, so it's locally stored
- DBeaver doesn't require username/password for SQLite
- Always backup before making changes to the database
- Be careful with DELETE queries (no undo)

### Best Practices

1. **Always Backup** - Before major changes
   ```bash
   cp db.sqlite3 db.sqlite3.backup
   ```

2. **Use Read-Only Mode** - For viewing only
   ```bash
   # Disable write permissions if just exploring
   chmod 444 db.sqlite3
   ```

3. **Don't Edit Production Data** - Unless you know what you're doing

4. **Test First** - Use test database before production

---

## 📱 Mobile/Remote Access

### For Remote Access to SQLite:

**Option 1: Use SSH Tunneling**
```
In DBeaver:
1. Configure SSH connection
2. Use tunnel to access the file
3. This securely forwards the connection
```

**Option 2: Convert to PostgreSQL**
For remote teams, migrate from SQLite to PostgreSQL for better multi-user access.

---

## 🐛 Troubleshooting

### "File not found" Error

**Solution**:
1. Check file path is correct
2. Verify `db.sqlite3` exists in project folder
3. Check file permissions: `ls -la db.sqlite3`
4. If read-only, change permissions:
   ```bash
   chmod 644 db.sqlite3
   ```

### "Database is locked" Error

**Solution**:
1. Close any other connections to the database
2. Stop Django development server
3. Wait a few seconds
4. Try connecting again

### "Cannot write to database" Error

**Solution**:
```bash
# Check permissions
ls -la db.sqlite3

# Fix permissions if needed
chmod 666 db.sqlite3

# Or change ownership
chown $USER db.sqlite3
```

### Connection Lost

**Solution**:
1. Close DBeaver connection
2. Reconnect
3. If still failing, restart DBeaver

---

## 📚 Additional Resources

- [DBeaver Documentation](https://dbeaver.com/docs/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [DBeaver SQLite Guide](https://dbeaver.io/docs/dbeaver/Database-drivers/SQLite/)

---

## ✨ Quick Reference

### Common DBeaver Shortcuts

| Action | Shortcut |
|--------|----------|
| New SQL Script | Ctrl+Alt+N |
| Execute Query | Ctrl+Enter |
| Execute All | Ctrl+Shift+Enter |
| Format Query | Ctrl+Shift+F |
| Find | Ctrl+F |
| Refresh | F5 |
| Connect | Ctrl+Shift+C |
| Disconnect | Ctrl+Shift+D |

---

## 🎓 Example Workflow

### 1. Connect to Database
- Launch DBeaver
- Create SQLite connection
- Navigate to `db.sqlite3`

### 2. Explore Tables
- Expand Tables
- Browse `base_user`, `base_room`, `base_message`
- View sample data

### 3. Write Query
- Open SQL Editor
- Write query to analyze data
- Execute and view results

### 4. Export Results
- Right-click result grid
- Select Export
- Choose format (CSV, JSON, etc.)

### 5. Backup
- Backup database if made changes
- Keep copy for safety

---

## ✅ Success Checklist

- [x] DBeaver installed
- [x] Created SQLite connection
- [x] Connected to db.sqlite3
- [x] Viewed tables and data
- [x] Can execute SQL queries
- [x] Understand table structure
- [x] Know how to export data
- [x] Know how to backup

---

**🎉 You're all set! Enjoy exploring your Study Bud database!**

For more help, visit the [DBeaver website](https://dbeaver.io/) or check the main documentation in the `/docs` folder.
