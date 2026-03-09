# 📰 News Platform REST API

A full-featured **News Platform REST API** built with **Django REST Framework** and **JWT Authentication**. This project provides a complete backend for a modern news application with support for articles, comments, reactions, bookmarks, analytics, and notifications.

---

## 🚀 Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3.x** | Programming Language |
| **Django 5.2** | Web Framework |
| **Django REST Framework 3.16** | REST API |
| **SimpleJWT** | JWT Authentication |
| **SQLite** | Database (development) |
| **Pillow** | Image Processing |

---

## 📁 Project Structure

```
news_project_drf/
├── accounts/          # User registration, auth, profiles, password management
├── articles/          # Articles, categories, tags CRUD
├── comments/          # Nested comments with replies
├── likes/             # Like/Dislike reactions on articles
├── bookmarks/         # Bookmark articles
├── analytics/         # Trending, most-liked, most-commented articles
├── notifications/     # User notification system
├── news/              # Project settings & configuration
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd news_project_drf
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # Linux/macOS
# venv\Scripts\activate         # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

---

## 🔐 Authentication

This project uses **JWT (JSON Web Tokens)** for authentication via `djangorestframework-simplejwt`.

| Endpoint | Method | Description |
|---|---|---|
| `/register/` | POST | Register a new user |
| `/login/` | POST | Obtain JWT token pair (access + refresh) |
| `/token/refresh/` | POST | Refresh access token |
| `/logout/` | POST | Blacklist refresh token |
| `/change-password/` | POST | Change password (authenticated) |
| `/forgot-password/` | POST | Request OTP for password reset |
| `/reset-password/` | POST | Reset password with OTP |

### Login Request Example

```json
POST /login/
{
    "email": "user@example.com",
    "password": "your_password"
}
```

### Login Response

```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

> **Note:** Include the access token in the `Authorization` header for authenticated requests:
> `Authorization: Bearer <access_token>`

---

## 📋 API Endpoints

### 👤 Accounts (`/`)

| Endpoint | Method | Auth | Description |
|---|---|---|---|
| `/register/` | POST | ❌ | Register user |
| `/login/` | POST | ❌ | Get JWT tokens |
| `/token/refresh/` | POST | ❌ | Refresh token |
| `/logout/` | POST | ✅ | Blacklist refresh token |
| `/profile/` | GET | ✅ | View profile |
| `/profile/` | PUT | ✅ | Update profile |
| `/change-password/` | POST | ✅ | Change password |
| `/forgot-password/` | POST | ❌ | Request password reset OTP |
| `/reset-password/` | POST | ❌ | Reset password with OTP |

### 📰 Articles (`/api/articles/`)

| Endpoint | Method | Auth | Description |
|---|---|---|---|
| `/api/articles/articles/` | GET | ❌ | List published articles |
| `/api/articles/articles/` | POST | ✅ | Create article (journalist/editor/admin) |
| `/api/articles/articles/{id}/` | GET | ❌ | Retrieve article (increments view count) |
| `/api/articles/articles/{id}/` | PUT/PATCH | ✅ | Update article |
| `/api/articles/articles/{id}/` | DELETE | ✅ | Delete article |
| `/api/articles/categories/` | GET/POST | - | List/Create categories |
| `/api/articles/tags/` | GET/POST | - | List/Create tags |

> **Search:** Append `?search=keyword` to search articles by title or content.
> **Filter by Category:** Append `?category=category-slug` to filter by category.

### 💬 Comments (`/api/comments/`)

| Endpoint | Method | Auth | Description |
|---|---|---|---|
| `/api/comments/comments/` | GET | ❌ | List comments (top-level, with nested replies) |
| `/api/comments/comments/` | POST | ✅ | Create comment |
| `/api/comments/comments/{id}/` | GET | ❌ | Retrieve comment |
| `/api/comments/comments/{id}/` | PUT/PATCH | ✅ | Update comment (owner only) |
| `/api/comments/comments/{id}/` | DELETE | ✅ | Delete comment (owner only) |

> **Filter by Article:** Append `?article=article_id` to filter comments by article.

### 👍 Likes/Reactions (`/api/likes/`)

| Endpoint | Method | Auth | Description |
|---|---|---|---|
| `/api/likes/articles/{id}/react/` | POST | ✅ | React to article (like/dislike/toggle) |
| `/api/likes/articles/{id}/stats/` | GET | ❌ | Get reaction stats (like/dislike counts) |
| `/api/likes/articles/{id}/likes/` | GET | ❌ | List users who liked article |
| `/api/likes/articles/{id}/dislikes/` | GET | ❌ | List users who disliked article |
| `/api/likes/articles/{id}/my-reaction/` | GET | ✅ | Get current user's reaction |

### 🔖 Bookmarks (`/api/bookmarks/`)

| Endpoint | Method | Auth | Description |
|---|---|---|---|
| `/api/bookmarks/articles/{id}/bookmark/` | POST | ✅ | Toggle bookmark (add/remove) |
| `/api/bookmarks/my-bookmarks/` | GET | ✅ | List user's bookmarks |
| `/api/bookmarks/articles/{id}/bookmark-stats/` | GET | ❌ | Get bookmark count for article |

### 📊 Analytics (`/api/analytics/`)

| Endpoint | Method | Auth | Description |
|---|---|---|---|
| `/api/analytics/trending/` | GET | ❌ | Top 10 trending articles (by views) |
| `/api/analytics/most-liked/` | GET | ❌ | Top 10 most liked articles |
| `/api/analytics/most-commented/` | GET | ❌ | Top 10 most commented articles |
| `/api/analytics/article-stats/{id}/` | GET | ❌ | Detailed stats for an article |

### 🔔 Notifications (`/api/notifications/`)

| Endpoint | Method | Auth | Description |
|---|---|---|---|
| `/api/notifications/my-notifications/` | GET | ✅ | List user's notifications |
| `/api/notifications/read/{id}/` | POST | ✅ | Mark notification as read |
| `/api/notifications/read-all/` | POST | ✅ | Mark all notifications as read |

---

## 👥 User Roles

| Role | Permissions |
|---|---|
| **Admin** | Full access to all CRUD operations |
| **Editor** | Create, update, delete articles |
| **Journalist** | Create, update, delete articles |
| **Reader** | Read articles, comment, like, bookmark (default role) |

---

## 🧪 Key Features

- **JWT Authentication** with token blacklisting on logout
- **Custom User Model** with email-based login
- **Auto Profile Creation** via Django signals on user registration
- **Role-Based Permissions** (Admin, Editor, Journalist, Reader)
- **Article Management** with categories, tags, and search
- **Nested Comments** with reply support
- **Like/Dislike Reactions** with toggle behavior
- **Bookmark System** with toggle behavior
- **Analytics Dashboard** — trending, most-liked, most-commented
- **Notification System** — auto-generated on article likes
- **OTP-Based Password Reset** (in-memory for development)
- **View Count Tracking** on article retrieval

---

## 📝 License

This project is for educational and development purposes.
