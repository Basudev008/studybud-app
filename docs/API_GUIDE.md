# Study Bud API Guide

## Overview

The API is now fully functional with proper error handling, authentication, and validation.

**Base URL**: `http://localhost:8000/api/`

---

## 📚 API Endpoints

### 1. Routes Documentation
```
GET /api/
```
Lists all available API endpoints.

**Response**: 200 OK
```json
[
    "GET /api",
    "GET /api/rooms",
    "GET /api/rooms/:id",
    "POST /api/rooms (authenticated)",
    "PUT /api/rooms/:id (authenticated)",
    "DELETE /api/rooms/:id (authenticated)",
    "GET /api/messages",
    "POST /api/messages (authenticated)",
    "DELETE /api/messages/:id (authenticated)"
]
```

---

### 2. Rooms

#### List All Rooms
```
GET /api/rooms/
```

**Response**: 200 OK
```json
[
    {
        "id": 1,
        "host": {
            "id": 1,
            "email": "basudev@email.com",
            "username": "basudev",
            "name": "Basudev Singh",
            "avatar": "/images/avatar.svg",
            "bio": "Django developer"
        },
        "topic": 1,
        "name": "Learn Python",
        "description": "Study group for Python beginners",
        "participants": [...],
        "message_set": [...],
        "created": "2024-12-26T10:00:00Z",
        "updated": "2024-12-26T10:00:00Z"
    }
]
```

#### Get Room Details
```
GET /api/rooms/<id>/
```

**Response**: 200 OK (Room object)

**Error Responses**:
- 404 Not Found: `{"error": "Room not found"}`

#### Create Room (Authenticated)
```
POST /api/rooms/
Content-Type: application/json
Authorization: Bearer <token>

{
    "name": "Advanced Django",
    "topic": "Django",
    "description": "For experienced Django developers"
}
```

**Required Fields**:
- `name` (string, max 200 chars)
- `topic` (string)
- `description` (optional string)

**Response**: 201 Created (Room object)

**Error Responses**:
- 400 Bad Request: Missing/invalid fields
- 401 Unauthorized: Not authenticated

#### Update Room (Authenticated, Host Only)
```
PUT /api/rooms/<id>/update/
Content-Type: application/json
Authorization: Bearer <token>

{
    "name": "Updated Name",
    "topic": "NewTopic",
    "description": "Updated description"
}
```

**Response**: 200 OK (Updated room object)

**Error Responses**:
- 403 Forbidden: Not the room host
- 404 Not Found: Room doesn't exist
- 401 Unauthorized: Not authenticated

#### Delete Room (Authenticated, Host Only)
```
DELETE /api/rooms/<id>/update/
Authorization: Bearer <token>
```

**Response**: 204 No Content

**Error Responses**:
- 403 Forbidden: Not the room host
- 404 Not Found: Room doesn't exist

---

### 3. Messages

#### List All Messages
```
GET /api/messages/
```

**Response**: 200 OK
```json
[
    {
        "id": 1,
        "user": {
            "id": 1,
            "email": "basudev@email.com",
            "username": "basudev",
            "name": "Basudev Singh",
            "avatar": "/images/avatar.svg",
            "bio": null
        },
        "room": 1,
        "body": "Great learning session!",
        "created": "2024-12-26T10:00:00Z",
        "updated": "2024-12-26T10:00:00Z"
    }
]
```

#### Create Message (Authenticated)
```
POST /api/messages/
Content-Type: application/json
Authorization: Bearer <token>

{
    "room_id": 1,
    "body": "Hello everyone!"
}
```

**Required Fields**:
- `room_id` (integer)
- `body` (string, 1-5000 characters)

**Response**: 201 Created (Message object)

**Error Responses**:
- 400 Bad Request: Empty message or message too long
- 401 Unauthorized: Not authenticated
- 404 Not Found: Room doesn't exist

#### Delete Message (Authenticated, Author Only)
```
DELETE /api/messages/<id>/delete/
Authorization: Bearer <token>
```

**Response**: 204 No Content

**Error Responses**:
- 403 Forbidden: Not the message author
- 404 Not Found: Message doesn't exist

---

## 🔐 Authentication

### Methods Supported

1. **Session Authentication** (for web browsers)
   - Login at `/admin` or through web interface
   - Automatically includes session cookie

2. **Token Authentication** (for API clients)
   - Requires `Authorization: Bearer <token>` header
   - Set up with Django REST Framework's TokenAuthentication

### Getting Authenticated

Via web:
```bash
curl -X POST http://localhost:8000/login \
  -d "email=basudev@email.com&password=password123"
```

Via API (requires token setup):
```bash
curl -X GET http://localhost:8000/api/rooms/ \
  -H "Authorization: Bearer your-token-here"
```

---

## 📊 HTTP Status Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | OK | GET request successful |
| 201 | Created | POST created resource |
| 204 | No Content | DELETE successful |
| 400 | Bad Request | Missing required fields |
| 401 | Unauthorized | Not authenticated |
| 403 | Forbidden | No permission (e.g., not room host) |
| 404 | Not Found | Room/message doesn't exist |
| 500 | Server Error | Unexpected server error |

---

## 🧪 Testing with cURL

### Test 1: Get API Routes
```bash
curl http://localhost:8000/api/
```

### Test 2: List Rooms
```bash
curl http://localhost:8000/api/rooms/
```

### Test 3: Get Specific Room
```bash
curl http://localhost:8000/api/rooms/1/
```

### Test 4: Try Creating Room (No Auth)
```bash
curl -X POST http://localhost:8000/api/rooms/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Test", "topic":"Python"}'
```
Result: `{"error": "Authentication required"}`

### Test 5: Try Invalid Room ID
```bash
curl http://localhost:8000/api/rooms/9999/
```
Result: `{"error": "Room not found"}`

---

## 🛠️ Testing with Postman

1. **Import Collection**:
   - Create new collection "Study Bud API"
   
2. **Create Requests**:
   - GET `http://localhost:8000/api/`
   - GET `http://localhost:8000/api/rooms/`
   - POST `http://localhost:8000/api/rooms/`
   
3. **Add Authentication**:
   - Login first at http://localhost:8000/admin
   - Or configure Bearer token in Authorization tab

---

## 📝 Error Handling Examples

### Missing Required Field
```bash
curl -X POST http://localhost:8000/api/rooms/ \
  -H "Content-Type: application/json" \
  -d '{"topic":"Python"}'
```
Response:
```json
{"error": "Room name is required"}
```

### Message Too Long
```bash
curl -X POST http://localhost:8000/api/messages/ \
  -H "Content-Type: application/json" \
  -d '{"room_id": 1, "body": "x" * 5001}'
```
Response:
```json
{"error": "Message must be 5000 characters or less"}
```

### Not Authorized
```bash
curl -X PUT http://localhost:8000/api/rooms/1/update/ \
  -H "Content-Type: application/json" \
  -d '{"name": "New Name"}'
```
Response:
```json
{"error": "You can only modify rooms you created"}
```

---

## 🚀 Integration Examples

### Python
```python
import requests

# List rooms
response = requests.get('http://localhost:8000/api/rooms/')
rooms = response.json()

# Create room (requires authentication)
headers = {'Authorization': 'Bearer your-token'}
data = {'name': 'New Room', 'topic': 'Python'}
response = requests.post(
    'http://localhost:8000/api/rooms/',
    json=data,
    headers=headers
)
```

### JavaScript
```javascript
// List rooms
fetch('http://localhost:8000/api/rooms/')
    .then(r => r.json())
    .then(rooms => console.log(rooms))

// Create room
fetch('http://localhost:8000/api/rooms/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer token'
    },
    body: JSON.stringify({
        name: 'New Room',
        topic: 'Python'
    })
})
```

---

## 📌 Important Notes

1. **Authentication**: Only GET endpoints are public. POST/PUT/DELETE require login.
2. **Host Only**: Only the room creator can update/delete their room.
3. **Author Only**: Only the message author can delete their message.
4. **Validation**: All input is validated. Invalid data returns 400 Bad Request.
5. **Logging**: All actions are logged. Check Django logs for details.

---

## 🐛 Troubleshooting

### "Room not found"
- Check room ID exists
- Verify ID is correct integer

### "Authentication required"
- Login first at `/admin`
- Or set up Bearer token

### "You can only modify rooms you created"
- Only the room host can update/delete
- Ask host for permission

### "Message must be 5000 characters or less"
- Keep message under 5000 characters

---

## 📚 Resources

- [Django REST Framework Docs](https://www.django-rest-framework.org/)
- [HTTP Status Codes](https://httpwg.org/specs/rfc7231.html#status.codes)
- [Postman Collection Documentation](https://learning.postman.com/)
