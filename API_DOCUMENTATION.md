# Partyfiy CMS REST API Documentation

## Base URL
```
http://localhost:8000/api/
```

## Authentication
The API uses session-based authentication. For dashboard operations, users must be authenticated.
Read-only endpoints do not require authentication.

---

## Endpoints

### 1. Features

#### List All Features
```
GET /api/features/
```

**Response (200):**
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Fast Booking",
      "description": "Book your party in seconds",
      "icon": "⚡",
      "order": 1
    },
    {
      "id": 2,
      "title": "Expert Planning",
      "description": "Professional party planners",
      "icon": "🎯",
      "order": 2
    }
  ]
}
```

**Query Parameters:**
- `page` - Page number (default: 1)
- `ordering` - Sort by field (default: order, created_at)

---

### 2. Pricing Plans

#### List All Pricing Plans
```
GET /api/pricing/
```

**Response (200):**
```json
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Basic",
      "plan_type": "basic",
      "price": "29.99",
      "currency": "USD",
      "billing_period": "month",
      "features": [
        "Up to 50 guests",
        "Basic customization",
        "Email support"
      ],
      "description": "Perfect for small gatherings",
      "is_popular": false,
      "order": 1
    },
    {
      "id": 2,
      "name": "Premium",
      "plan_type": "premium",
      "price": "99.99",
      "currency": "USD",
      "billing_period": "month",
      "features": [
        "Up to 500 guests",
        "Full customization",
        "Priority support",
        "Dedicated coordinator"
      ],
      "description": "For large corporate events",
      "is_popular": true,
      "order": 2
    }
  ]
}
```

---

### 3. Blog Posts

#### List Published Blog Posts
```
GET /api/blog/
```

**Features:**
- Only returns published posts
- Paginated by default (20 per page)
- Ordered by newest first

**Response (200):**
```json
{
  "count": 5,
  "next": "http://localhost:8000/api/blog/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "How to Plan the Perfect Party",
      "slug": "how-to-plan-the-perfect-party",
      "excerpt": "Tips and tricks for planning your dream event",
      "content": "Full article content here...",
      "featured_image": "https://example.com/image.jpg",
      "author": "Partyfiy Team",
      "category": "Tips",
      "published_at": "2026-06-08T10:30:00Z",
      "created_at": "2026-06-08T09:00:00Z"
    }
  ]
}
```

**Query Parameters:**
- `page` - Page number
- `category` - Filter by category

#### Get Specific Blog Post
```
GET /api/blog/{slug}/
```

**Example:**
```
GET /api/blog/how-to-plan-the-perfect-party/
```

**Response (200):**
```json
{
  "id": 1,
  "title": "How to Plan the Perfect Party",
  "slug": "how-to-plan-the-perfect-party",
  "excerpt": "Tips and tricks for planning your dream event",
  "content": "Full article content here...",
  "featured_image": "https://example.com/image.jpg",
  "author": "Partyfiy Team",
  "category": "Tips",
  "published_at": "2026-06-08T10:30:00Z",
  "created_at": "2026-06-08T09:00:00Z"
}
```

---

### 4. FAQs

#### List Active FAQs
```
GET /api/faqs/
```

**Features:**
- Only returns active FAQs
- Grouped by category
- Ordered by category and display order

**Response (200):**
```json
{
  "count": 8,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "question": "How far in advance should I book?",
      "answer": "We recommend booking at least 2 weeks in advance.",
      "category": "Booking",
      "order": 1
    },
    {
      "id": 2,
      "question": "What payment methods do you accept?",
      "answer": "We accept all major credit cards, PayPal, and bank transfers.",
      "category": "Payment",
      "order": 1
    }
  ]
}
```

**Query Parameters:**
- `page` - Page number
- `ordering` - Sort by field (default: category, order)

---

### 5. Testimonials

#### List Testimonials
```
GET /api/testimonials/
```

**Features:**
- Featured testimonials appear first
- Star ratings included
- Ordered by featured status then order

**Response (200):**
```json
{
  "count": 12,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "client_name": "Sarah Johnson",
      "client_title": "Event Manager",
      "client_company": "Tech Startup Inc",
      "client_image": "https://example.com/sarah.jpg",
      "content": "Partyfiy made our company party amazing!",
      "rating": 5,
      "is_featured": true,
      "order": 1
    },
    {
      "id": 2,
      "client_name": "Mike Chen",
      "client_title": "CEO",
      "client_company": "Creative Agency",
      "client_image": "https://example.com/mike.jpg",
      "content": "Best party planning service we've used.",
      "rating": 5,
      "is_featured": true,
      "order": 2
    }
  ]
}
```

---

### 6. Site Settings

#### Get Site Settings
```
GET /api/site-settings/
```

**Response (200):**
```json
{
  "contact_email": "info@partyfiy.com",
  "contact_phone": "+1-555-123-4567",
  "contact_address": "123 Main St, New York, NY 10001",
  "facebook_url": "https://facebook.com/partyfiy",
  "twitter_url": "https://twitter.com/partyfiy",
  "instagram_url": "https://instagram.com/partyfiy",
  "linkedin_url": "https://linkedin.com/company/partyfiy",
  "site_title": "Partyfiy",
  "site_description": "The easiest way to plan your perfect party"
}
```

---

### 7. Privacy Policy

#### Get Privacy Policy
```
GET /api/privacy-policy/
```

**Response (200):**
```json
{
  "id": 1,
  "title": "Privacy Policy",
  "content": "Full privacy policy content here...",
  "effective_date": "2026-01-01",
  "last_updated": "2026-06-08T14:30:00Z"
}
```

**Response (404):**
```json
{
  "detail": "Privacy policy not found"
}
```

---

### 8. Contact Form

#### Submit Contact Message
```
POST /api/contact/
Content-Type: application/json
```

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+1-555-987-6543",
  "subject": "Inquiry about party planning",
  "message": "I would like to inquire about your services for my daughter's 16th birthday party."
}
```

**Required Fields:**
- `name` - String (max 200 chars)
- `email` - Valid email address
- `subject` - String (max 300 chars)
- `message` - String (required)

**Optional Fields:**
- `phone` - String (max 20 chars)

**Response (201):**
```json
{
  "message": "Contact message submitted successfully"
}
```

**Response (400):**
```json
{
  "name": ["This field is required."],
  "email": ["Enter a valid email address."],
  "subject": ["This field is required."],
  "message": ["This field may not be blank."]
}
```

---

## Pagination

All list endpoints support pagination:

```
GET /api/features/?page=2
```

**Response includes:**
```json
{
  "count": 50,
  "next": "http://localhost:8000/api/features/?page=3",
  "previous": "http://localhost:8000/api/features/?page=1",
  "results": [...]
}
```

**Default page size:** 20 items
**Configure in settings.py:**
```python
REST_FRAMEWORK = {
    'PAGE_SIZE': 20
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Invalid request parameters",
  "details": {
    "field_name": ["Error message"]
  }
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## Request Examples

### Using curl

#### Get all features
```bash
curl http://localhost:8000/api/features/
```

#### Get blog post by slug
```bash
curl http://localhost:8000/api/blog/my-blog-slug/
```

#### Submit contact form
```bash
curl -X POST http://localhost:8000/api/contact/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-123-4567",
    "subject": "Inquiry",
    "message": "I have a question about your services"
  }'
```

### Using JavaScript/Fetch

#### Get features
```javascript
fetch('http://localhost:8000/api/features/')
  .then(response => response.json())
  .then(data => console.log(data));
```

#### Submit contact form
```javascript
fetch('http://localhost:8000/api/contact/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    name: 'John Doe',
    email: 'john@example.com',
    phone: '+1-555-123-4567',
    subject: 'Inquiry',
    message: 'I have a question about your services'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

### Using PHP

#### Get features
```php
$response = file_get_contents('http://localhost:8000/api/features/');
$data = json_decode($response, true);
print_r($data);
```

#### Submit contact form
```php
$data = array(
    'name' => 'John Doe',
    'email' => 'john@example.com',
    'phone' => '+1-555-123-4567',
    'subject' => 'Inquiry',
    'message' => 'I have a question about your services'
);

$options = array(
    'http' => array(
        'header'  => "Content-type: application/json\r\n",
        'method'  => 'POST',
        'content' => json_encode($data)
    )
);

$context  = stream_context_create($options);
$response = file_get_contents('http://localhost:8000/api/contact/', false, $context);
$result = json_decode($response, true);
print_r($result);
```

---

## Rate Limiting

Currently not implemented. For production, consider adding:
```bash
pip install djangorestframework-throttling
```

---

## CORS

Configure allowed origins in `settings.py`:
```python
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
    "https://www.yourdomain.com",
]
```

---

## API Response Times

Expected response times:
- Single resource: < 50ms
- List endpoint (20 items): < 100ms
- Contact form submission: < 200ms (includes email)

---

## Versioning

Currently at API version 1 (v1). Future versions may be available at:
```
GET /api/v2/...
```

---

## Status Codes Reference

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid parameters |
| 404 | Not Found - Resource not found |
| 500 | Server Error - Internal error |
| 503 | Service Unavailable - Server maintenance |

---

## Support

For API issues or questions, check:
1. Request format (JSON headers)
2. Field requirements and types
3. CORS configuration
4. Server logs

