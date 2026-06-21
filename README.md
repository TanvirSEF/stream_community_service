# OMNI STREAM — Community Service

> Community chat rooms, discussion threads, announcements, and moderation tools for the OMNI STREAM platform.

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)](https://fastapi.tiangolo.com)
[![MongoDB](https://img.shields.io/badge/MongoDB-7.0-green.svg)](https://mongodb.com)
[![Redis](https://img.shields.io/badge/Redis-7.0-red.svg)](https://redis.io)

---

## 📋 Service Overview

| Attribute | Details |
|-----------|---------|
| **Service Name** | Community Service |
| **Technology** | Python 3.11 + FastAPI |
| **Port** | 8012 |
| **Priority** | P2 (Medium) |
| **Primary Database** | MongoDB |
| **Cache** | Redis |
| **Real-time** | WebSocket |
| **Kafka** | ❌ NOT used |
| **Purpose** | Community chat rooms, discussion threads, announcements, moderation |

---

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose
- Python 3.11+ (for local development)

### Environment Setup

```bash
# 1. Clone the repository
git clone <repository-url>
cd omni-stream-community-service

# 2. Create .env file
cat > .env << EOF
PROJECT_NAME=omni-community-service
DEBUG=True
MONGODB_URL=mongodb://mongodb:27017/community
REDIS_URL=redis://redis:6379
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
API_V1_STR=/api/v1
EOF

# 3. Start services with Docker Compose
docker-compose up -d

# 4. Verify health checks
curl http://localhost:8012/health
curl http://localhost:8012/ready
```

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
uvicorn app.main:app --host 0.0.0.0 --port 8012 --reload
```

---

## 📦 Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Framework** | FastAPI | High-performance async API framework |
| **ODM** | Beanie | Async MongoDB ODM for Python |
| **Database** | MongoDB 7 | Document store for posts, messages, rooms |
| **Cache** | Redis 7 | Real-time presence, rate limiting, sessions |
| **WebSocket** | Native FastAPI | Real-time chat connections |
| **Auth** | JWT | Stateless authentication via API Gateway |
| **Container** | Docker | Consistent deployment environment |

---

## 🏗️ Project Structure

```
omni-stream-community-service/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI app, lifespan, WebSocket endpoint
│   ├── core/
│   │   ├── config.py              # Application settings (Pydantic)
│   │   ├── security.py            # JWT decoding utilities
│   │   └── exceptions.py          # Custom exception classes
│   ├── db/
│   │   ├── mongodb.py             # Beanie/MongoDB initialization
│   │   └── redis.py               # Redis client + get_redis() helper
│   ├── models/
│   │   ├── __init__.py            # Document registry
│   │   ├── room.py                # Room document
│   │   ├── message.py             # Message document
│   │   ├── post.py                # Post document
│   │   ├── comment.py             # Comment document
│   │   ├── reaction.py            # Reaction document
│   │   ├── announcement.py        # Announcement document
│   │   ├── report.py              # Report document
│   │   └── ban.py                 # Ban document
│   ├── api/
│   │   ├── deps.py                # JWT dependency injection
│   │   └── v1/
│   │       ├── rooms.py           # Room endpoints
│   │       ├── messages.py        # Message endpoints
│   │       ├── posts.py           # Post endpoints
│   │       ├── comments.py        # Comment endpoints
│   │       ├── reactions.py       # Reaction endpoints
│   │       ├── announcements.py   # Announcement endpoints
│   │       └── moderation.py      # Moderation endpoints
│   ├── services/
│   │   ├── room_service.py        # Room business logic
│   │   ├── message_service.py     # Message business logic
│   │   ├── post_service.py        # Post business logic
│   │   ├── comment_service.py     # Comment business logic
│   │   ├── reaction_service.py    # Reaction business logic
│   │   ├── announcement_service.py # Announcement business logic
│   │   ├── moderation_service.py  # Moderation business logic
│   │   └── connection_manager.py  # WebSocket connection manager
│   └── utils/
│       └── helpers.py             # ObjectId conversion utilities
├── .env                           # Environment variables (not committed)
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md                      # This file
```

---

## 📖 API Documentation

### Base URL

```
http://localhost:8012/api/v1/community
```

### Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <jwt-token>
```

### Endpoints Overview

#### 🏠 Rooms

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/rooms` | JWT | List all active rooms |
| GET | `/rooms/{roomId}` | JWT | Get room details |
| POST | `/rooms` | Admin | Create new room |
| PUT | `/rooms/{roomId}` | Admin | Update room settings |
| POST | `/rooms/{roomId}/join` | JWT | Join a room |
| POST | `/rooms/{roomId}/leave` | JWT | Leave a room |

#### 💬 Messages

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/rooms/{roomId}/messages` | JWT | Get chat history (paginated) |
| POST | `/rooms/{roomId}/messages` | JWT | Send a message |
| DELETE | `/rooms/{roomId}/messages/{messageId}` | JWT/Admin | Soft delete message |
| PUT | `/rooms/{roomId}/messages/{messageId}/pin` | Admin | Pin/unpin message |

#### 📝 Posts

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/posts` | JWT | List community feed |
| POST | `/posts` | JWT | Create post |
| GET | `/posts/{postId}` | JWT | Get post details |
| PUT | `/posts/{postId}` | JWT | Update post (owner only) |
| DELETE | `/posts/{postId}` | JWT/Admin | Soft delete post |

#### 💭 Comments

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/posts/{postId}/comments` | JWT | List comments |
| POST | `/posts/{postId}/comments` | JWT | Add comment |
| PUT | `/posts/{postId}/comments/{commentId}` | JWT | Edit comment |
| DELETE | `/posts/{postId}/comments/{commentId}` | JWT/Admin | Soft delete comment |

#### 😀 Reactions

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/posts/{postId}/reactions` | JWT | Toggle reaction on post |
| POST | `/rooms/{roomId}/messages/{messageId}/react` | JWT | Toggle reaction on message |

#### 📢 Announcements

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/announcements` | JWT | List announcements |
| POST | `/announcements` | Admin | Create announcement |
| PUT | `/announcements/{announcementId}` | Admin | Update announcement |
| DELETE | `/announcements/{announcementId}` | Admin | Archive announcement |

#### 🛡️ Moderation

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/report` | JWT | Report content |
| POST | `/moderation/mute/{userId}` | Admin | Mute user |
| DELETE | `/moderation/mute/{userId}` | Admin | Unmute user |
| POST | `/moderation/ban/{userId}` | Admin | Ban user |
| GET | `/moderation/reports` | Admin | List reports |

#### 🔌 WebSocket

| Endpoint | Auth | Description |
|----------|------|-------------|
| `WS /ws/rooms/{roomId}?token={jwt}` | JWT (query param) | Real-time chat connection |

---

## 🔌 WebSocket Protocol

### Client → Server Events

```json
// Send a message
{ "type": "message", "content": "Hello everyone!" }

// Typing indicators
{ "type": "typing_start" }
{ "type": "typing_stop" }

// Keepalive
{ "type": "ping" }
```

### Server → Client Events

```json
// New message received
{ "type": "message", "data": { "message_id": "...", "username": "...", "content": "..." } }

// Typing indicator
{ "type": "typing", "data": { "user_id": "...", "username": "...", "is_typing": true } }

// User joined room
{ "type": "user_joined", "data": { "user_id": "...", "username": "...", "live_count": 5 } }

// User left room
{ "type": "user_left", "data": { "user_id": "...", "username": "...", "live_count": 4 } }

// Keepalive response
{ "type": "pong" }

// Error
{ "type": "error", "data": { "detail": "You are muted." } }
```

---

## 🗄️ Database Schema

### MongoDB Collections

#### community_rooms

| Field | Type | Notes |
|-------|------|-------|
| `_id` | ObjectId | Primary key |
| `name` | str | Unique, indexed |
| `slug` | str | Unique, indexed (URL-friendly) |
| `description` | str | Room description |
| `category` | str | Indexed (Sports, Movies, Tech Support, General) |
| `icon_url` | str | Optional |
| `max_capacity` | int | Default 500 (FR-180) |
| `current_member_count` | int | Default 0 |
| `is_active` | bool | Default True |
| `is_official` | bool | Default True |
| `is_readonly` | bool | Default False |
| `created_at` | datetime | Auto-generated |
| `updated_at` | datetime | Auto-generated |

#### chat_messages

| Field | Type | Notes |
|-------|------|-------|
| `_id` | ObjectId | Primary key |
| `room_id` | ObjectId | Foreign key (indexed) |
| `user_id` | str | Indexed |
| `username` | str | Display name |
| `avatar_url` | str | Optional |
| `content` | str | Max 2000 chars |
| `mentions` | list[str] | User IDs mentioned |
| `reply_to_id` | str | Optional (threaded replies) |
| `is_pinned` | bool | Default False |
| `is_deleted` | bool | Default False (soft delete) |
| `created_at` | datetime | Auto-generated |
| `expires_at` | datetime | TTL index — 30 days (FR-191) |

#### community_posts

| Field | Type | Notes |
|-------|------|-------|
| `_id` | ObjectId | Primary key |
| `author_id` | str | Indexed (user_id) |
| `user_name` | str | Indexed (display name) |
| `title` | str | Unique, indexed |
| `content` | str | Post body |
| `tags` | list[str] | Categories/keywords |
| `image_url` | str | Optional (FR-086) |
| `is_pinned` | bool | Default False |
| `is_deleted` | bool | Default False (soft delete) |
| `likes_count` | int | Default 0 |
| `view_count` | int | Default 0 |
| `comment_count` | int | Default 0 |
| `created_at` | datetime | Auto-generated |
| `updated_at` | datetime | Auto-generated |

#### comments

| Field | Type | Notes |
|-------|------|-------|
| `_id` | ObjectId | Primary key |
| `post_id` | ObjectId | Foreign key (indexed) |
| `parent_comment_id` | str | Optional (nested replies) |
| `user_id` | str | Indexed |
| `username` | str | Display name |
| `body` | str | Max 2000 chars |
| `mentions` | list[str] | User IDs mentioned |
| `is_deleted` | bool | Default False |
| `created_at` | datetime | Auto-generated |

#### reactions

| Field | Type | Notes |
|-------|------|-------|
| `_id` | ObjectId | Primary key |
| `target_id` | str | Indexed (post/message/comment ID) |
| `target_type` | str | Indexed (post, message, comment) |
| `user_id` | str | Indexed |
| `emoji` | str | From allowed set only |
| `is_deleted` | bool | Default False (soft delete) |
| `deleted_at` | datetime | Soft delete timestamp |
| `created_at` | datetime | Auto-generated |

**Unique Index:** (target_id, target_type, user_id, emoji) — prevents duplicates

#### announcements

| Field | Type | Notes |
|-------|------|-------|
| `_id` | ObjectId | Primary key |
| `title` | str | Min 5, max 100 chars |
| `body` | str | Announcement content |
| `author_id` | str | Admin user ID |
| `is_pinned` | bool | Default False |
| `status` | str | Indexed (active, archived) |
| `is_deleted` | bool | Default False (soft delete) |
| `created_at` | datetime | Auto-generated |
| `updated_at` | datetime | Auto-generated |

### Redis Keys

| Key Pattern | Type | TTL | Purpose |
|-------------|------|-----|---------|
| `room:{roomId}:members` | Set | 24h | Live presence tracking (FR-180) |
| `room:{roomId}:typing:{userId}` | String | 5s | Typing indicators (FR-183) |
| `rate:{roomId}:{userId}:last_message` | String | 2s | Anti-spam rate limit (NFR-024) |
| `mute:{userId}` | String | Variable | Muted users (FR-189) |
| `ban:{userId}` | String | Permanent | Banned users (FR-189) |
| `strikes:{userId}` | String | 90 days | Strike counter (FR-088) |

---

## ⚙️ Configuration

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `PROJECT_NAME` | No | `omni-community-service` | Service name |
| `DEBUG` | No | `False` | Debug mode |
| `API_V1_STR` | No | `/api/v1` | API version prefix |
| `MONGODB_URL` | **Yes** | — | MongoDB connection string |
| `REDIS_URL` | **Yes** | — | Redis connection string |
| `SECRET_KEY` | **Yes** | — | JWT secret |
| `ALGORITHM` | No | `HS256` | JWT algorithm |

### Docker Compose Services

- **community-service**: FastAPI application (port 8012)
- **mongodb**: MongoDB 7 database (port 27017)
- **redis**: Redis 7 cache (port 6379)

---

## 📋 Functional Requirements

| FR | Requirement | Implementation |
|----|-------------|----------------|
| FR-082 | Chat rooms by topic/interest | Room model with category field |
| FR-083 | Discussion threads | Post + Comment models |
| FR-084 | News and announcements feed | Announcement model |
| FR-085 | User mentions and notifications | Parse @username, store mentions list |
| FR-086 | Content sharing | image_url in posts/messages |
| FR-087 | Moderation tools (report, block) | Report endpoint, ban/mute service |
| FR-088 | Community guidelines enforcement | 3-strike ban policy |
| FR-180 | Real-time chat (max 500 users) | WebSocket + Redis presence, max_capacity |
| FR-181 | Topic-based channels | Room.category field |
| FR-183 | Typing indicators | Redis key with 5s TTL |
| FR-185 | Message reactions (emoji) | Reaction model |
| FR-189 | Moderation (mute, ban, report) | Redis mute key, MongoDB ban flag |
| FR-190 | Admin announcements | Message.is_pinned, pin endpoint |
| FR-191 | 30-day chat history | MongoDB TTL index on expires_at |

---

## 🔒 Non-Functional Requirements

| NFR | Requirement | Implementation |
|-----|-------------|----------------|
| NFR-002 | API response time <200ms | Redis caching for hot data |
| NFR-007 | Horizontal scaling | Stateless FastAPI, shared Redis |
| NFR-012 | 99.99% uptime | Docker healthchecks, graceful shutdown |
| NFR-017 | TLS 1.3 encryption | Handled by API Gateway (Kong) |
| NFR-020 | OWASP Top 10 compliance | JWT auth, input validation, rate limiting |
| NFR-022 | GDPR compliance | Soft delete, data retention policies |
| NFR-024 | Rate limiting/DDoS protection | Redis rate limiting (2s cooldown) |
| NFR-038 | Content filtering | Profanity filter in moderation |
| NFR-047 | Message delivery <100ms | WebSocket direct delivery |

---

## 🎯 Key Implementation Details

### Soft Delete Pattern

All content (posts, messages, comments, reactions, announcements) uses soft delete:

```python
# Instead of: await post.delete()
# Use:
post.is_deleted = True
post.deleted_at = datetime.now(timezone.utc)
await post.save()
```

Queries automatically exclude soft-deleted items with `is_deleted != True`.

### Redis Presence Tracking

Real-time room capacity uses Redis sets, not MongoDB counts:

```python
# Check capacity
live_count = await redis.scard(f"room:{room_id}:members")
if live_count >= room.max_capacity:
    raise Exception("Room full")

# Track presence
await redis.sadd(f"room:{room_id}:members", user_id)
await redis.expire(f"room:{room_id}:members", 86400)  # 24h TTL
```

### ObjectId Conversion

All API responses convert MongoDB ObjectIds to strings for consistency:

```python
from app.utils.helpers import convert_id

response = document.model_dump()
response['id'] = convert_id(document)
response['author_id'] = convert_id(document.author_id)
```

### Allowed Emoji Set (FR-185)

```python
ALLOWED_EMOJIS = {"👍", "👎", "❤️", "😂", "😮", "😢", "🔥", "👏", "🎉", "💯"}
```

### Room Categories (FR-181)

```python
ROOM_CATEGORIES = ["Sports", "Movies", "Tech Support", "General"]
```

---

## 🧪 Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Health check
curl http://localhost:8012/health

# Ready check
curl http://localhost:8012/ready
```

---

