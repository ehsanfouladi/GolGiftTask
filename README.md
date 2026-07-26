# GolGiftTask

A full-stack customer support ticketing system developed as a technical assessment.

The project allows customers to create and manage support tickets related to their orders while providing support staff with an administrative interface to handle conversations, attachments, and ticket lifecycle management.

---

# Features

## Customer Portal

* View personal orders
* Create one support ticket per order
* Exchange messages with support
* Upload image attachments
* View conversation history
* Reopen eligible closed tickets
* View driver information when an order has been shipped

## Support / Administration

* Manage all customer tickets
* Reply to customer messages
* Close tickets
* View uploaded attachments
* Review order and customer information
* Track unanswered customer messages
* Filter and search tickets using Django Admin

---

# Tech Stack

## Backend

* Python 3.13
* Django 6
* Django REST Framework
* SQLite
* Gunicorn

## Frontend

* Next.js 16
* React
* TypeScript
* TanStack Query
* React Hook Form
* shadcn/ui
* Tailwind CSS

## Infrastructure

* Docker
* Docker Compose
* Nginx

---

# Architecture

The backend follows a layered architecture to separate responsibilities.

```
Views
   │
   ▼
Serializers
   │
   ▼
Services
   │
   ▼
Models
```

Business logic is intentionally implemented inside dedicated service classes instead of Django views or serializers. This keeps the API layer thin and makes the application easier to maintain and test.

Examples include:

* TicketService
* MessageService
* NotificationService

---

# Project Structure

```
.
├── backend
├── frontend
├── nginx
├── docker-compose.yml
└── README.md
```

---

# Running the Project

## 1. Build and start the containers

```bash
docker compose up --build -d
```

## 2. Apply database migrations

```bash
docker compose exec backend python manage.py migrate
```

## 3. Create an administrator

```bash
docker compose exec backend python manage.py createsuperuser
```

## 4. (Optional) Load demo data

```bash
docker compose exec backend python manage.py seed_demo
```

---

# Available Services

| Service      | URL                     |
| ------------ | ----------------------- |
| Frontend     | http://localhost        |
| Backend API  | http://localhost/api/   |
| Django Admin | http://localhost/admin/ |

---

# Ticket Workflow

```
Customer creates ticket
        │
        ▼
      OPEN
        │
        │ Support replies
        ▼
     PENDING
        │
        │ Customer replies
        ▼
      OPEN
        │
        │ Ticket closed
        ▼
     CLOSED
        │
        │ Eligible order (≤ 7 days after delivery)
        ▼
   Reopened as OPEN
```

---

# Implemented Requirements

## Ticket List

* ✅ Ticket ID
* ✅ Order ID
* ✅ Customer name
* ✅ Ticket status
* ✅ Creation time
* ✅ Last message timestamp
* ✅ Unanswered message count

## Ticket Details

* ✅ Conversation history
* ✅ Timestamp for every message
* ✅ Uploaded image attachments
* ✅ Driver information for shipped orders
* ✅ Ticket closing
* ✅ Ticket reopening (when allowed)

## Validation

### Backend

* Image file validation
* Maximum attachment size validation
* File type validation
* Serializer validation
* Permission validation

### Frontend

* Image-only file picker
* Client-side image validation

---

# Assumptions

The following assumptions were made during implementation:

* One ticket can exist for each order.
* Only authenticated customers may access their own tickets.
* Support staff can access all tickets.
* Only image attachments are supported.
* Tickets can only be reopened if the related order is eligible according to the business rules.
* A support reply changes the ticket status to **Pending**.
* A customer reply changes the ticket status back to **Open**.

---

# Design Decisions & Trade-offs

To keep the project focused on the assessment scope, several design decisions were made.

### Database

SQLite is used to minimize setup complexity while remaining sufficient for the expected workload.

### Background Tasks

The project uses Django Tasks instead of Celery and Redis to reduce infrastructure requirements.

### File Storage

Attachments are stored on the local filesystem. In a production environment this could easily be replaced with cloud storage such as Amazon S3 or Google Cloud Storage.

### Notifications

Notification logic is encapsulated inside a dedicated service, making it straightforward to integrate email, SMS, or push notifications in the future.

### Docker

The application is fully containerized using:

* Django + Gunicorn
* Next.js production server
* Nginx reverse proxy

No external database or cache server is required.

---

# Future Improvements

Given additional development time, the following enhancements would be prioritized:

* Comprehensive unit and integration tests
* WebSocket-based live messaging
* Email notifications
* Pagination for large conversations
* Image thumbnails and previews
* Advanced ticket filtering
* Full-text search
* Dashboard analytics
* Audit logging
* CI/CD pipeline
* Cloud object storage for attachments

---

# Time Spent

Approximately **20 hours** over four days.

| Day       | Start |   End |
| --------- | ----: | ----: |
| Wednesday | 13:00 | 14:00 |
| Wednesday | 15:00 | 17:00 |
| Wednesday | 19:55 | 21:00 |
| Thursday  | 12:30 | 14:50 |
| Friday    | 01:20 | 03:37 |
| Friday    | 11:00 | 14:15 |
| Friday    | 15:45 | 17:00 |
| Friday    | 18:45 | 20:46 |
| Saturday  | 13:00 | 14:15 |
| Saturday  | 15:00 | 18:00 |
| Saturday  | 22:00 | 23:59 |
| Sunday    | 00:40 | 01:50 |
| Sunday    | 10:46 | 15:30 |

---

# Notes

The primary goal of this project was to produce clean, maintainable, and well-structured code while implementing the requested functionality. Particular attention was given to separation of concerns, readable API design, reusable service classes, and a straightforward deployment process using Docker Compose.
