# Partyfiy CMS Backend

A production-ready Django CMS backend for managing dynamic website content. This system provides a custom admin dashboard for non-technical users to manage features, pricing, blog posts, FAQs, testimonials, and more. A REST API exposes this content for consumption by PHP-based or any other frontend.

## Project Structure

```
partyfiy/
├── manage.py
├── db.sqlite3
├── partyfiy/                 # Main project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── users/                   # Authentication app
│   ├── models.py           # CustomUser model
│   ├── views.py            # Login/logout views
│   └── urls.py
├── content/                # Content management app
│   ├── models.py           # All content models
│   └── admin.py            # Django admin configuration
├── dashboard/              # Dashboard backend
│   ├── views.py            # All CRUD views
│   ├── urls.py
│   └── templates/
├── api/                    # REST API
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
└── templates/              # Dashboard templates
```

## Core Features

### 1. **Content Management Models**
- **Feature**: Main page features
- **PricingPlan**: Pricing tiers with features list
- **BlogPost**: Blog articles with publish/unpublish support
- **FAQ**: Frequently asked questions
- **Testimonial**: Customer testimonials and reviews
- **ContactMessage**: Contact form submissions
- **SiteSettings**: Site-wide configuration (singleton)
- **PrivacyPolicy**: Privacy policy content

### 2. **Dashboard Features**
- **User Authentication**: Custom login system for dashboard access
- **Protected Routes**: All dashboard routes require authentication
- **Sidebar Navigation**: Easy access to all content sections
- **CRUD Operations**: Full Create, Read, Update, Delete for each content type
- **Responsive Design**: Works on mobile and desktop

### 3. **REST API Endpoints**
All endpoints are read-only for PHP frontend consumption:
- `GET /api/features/` - List all features
- `GET /api/pricing/` - List all pricing plans
- `GET /api/blog/` - List published blog posts
- `GET /api/blog/{slug}/` - Get specific blog post
- `GET /api/faqs/` - List all active FAQs
- `GET /api/testimonials/` - List all testimonials
- `GET /api/site-settings/` - Get site settings
- `GET /api/privacy-policy/` - Get privacy policy
- `POST /api/contact/` - Submit contact form

### 4. **Email Functionality**
- Contact form submissions automatically send emails to info@partyfiy.com
- Email configuration via Django settings
- Basic spam protection

## Installation & Setup

### 1. Prerequisites
- Python 3.8+
- Django 6.0+
- pip

### 2. Install Dependencies
```bash
pip install django djangorestframework django-cors-headers
```

### 3. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser
```bash
python manage.py createsuperuser
```

Then grant dashboard access:
```bash
python manage.py shell
from users.models import CustomUser
user = CustomUser.objects.get(username='your_username')
user.is_dashboard_user = True
user.save()
exit()
```

### 5. Run Development Server
```bash
python manage.py runserver
```

Access the dashboard at: `http://localhost:8000/dashboard/`

## Configuration

### Email Settings (settings.py)
Update these settings for production:

```python
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'noreply@partyfiy.com'
```

### CORS Settings
Update allowed origins in production:

```python
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
    "https://www.yourdomain.com",
]
```

### Security Settings (Production)
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECRET_KEY = 'use-environment-variable'
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

## API Usage Examples

### Get All Features
```bash
curl http://localhost:8000/api/features/
```

### Get Published Blog Posts
```bash
curl http://localhost:8000/api/blog/?page=1
```

### Get Specific Blog Post
```bash
curl http://localhost:8000/api/blog/my-blog-slug/
```

### Submit Contact Form
```bash
curl -X POST http://localhost:8000/api/contact/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "subject": "Inquiry",
    "message": "I have a question about your services"
  }'
```

### Get Site Settings
```bash
curl http://localhost:8000/api/site-settings/
```

## Dashboard Access

### Login
1. Navigate to `http://localhost:8000/auth/login/`
2. Enter dashboard user credentials
3. You'll be redirected to dashboard overview

### Dashboard Sections

#### Features Management
- **List**: View all features with order and creation date
- **Create**: Add new feature with title, description, and icon
- **Edit**: Modify existing features
- **Delete**: Remove features

#### Pricing Plans
- **Create pricing tiers** with features list
- **Mark as popular** to highlight premium plans
- **Set order** for display sequence
- **Include feature descriptions** as JSON list

#### Blog Posts
- **Write content** with title, excerpt, and full content
- **Upload featured image** URL
- **Categorize posts** for organization
- **Publish/Unpublish** posts with automatic timestamps
- **Draft support** for work-in-progress articles

#### FAQ Section
- **Organize by category**
- **Set display order**
- **Enable/Disable** individual FAQs
- **Full CRUD** operations

#### Testimonials
- **Star ratings** (1-5 stars)
- **Feature testimonials** for homepage
- **Client information** (name, title, company, image)
- **Ordering** for display priority

#### Contact Messages
- **View submissions** from contact form
- **Filter by status** (New, Read, Responded, Archived)
- **Add response notes**
- **Update status** for tracking

#### Site Settings
- **Contact information** (email, phone, address)
- **Social media links** (Facebook, Twitter, Instagram, LinkedIn)
- **Site title and description**
- **Singleton model** - only one settings instance

#### Privacy Policy
- **Rich content editor** for policy text
- **Effective date tracking**
- **Last updated timestamp**
- **Single page** management

## Database Models Reference

### Feature
```python
- title: CharField(200)
- description: TextField
- icon: CharField(100, blank=True)
- order: IntegerField(default=0)
- created_at: DateTimeField(auto_now_add=True)
- updated_at: DateTimeField(auto_now=True)
```

### PricingPlan
```python
- name: CharField(100)
- plan_type: Choice(basic, standard, premium, enterprise)
- price: DecimalField(10, 2)
- currency: CharField(3, default='USD')
- billing_period: CharField(50, default='month')
- features: JSONField (list of features)
- is_popular: BooleanField(default=False)
- order: IntegerField(default=0)
```

### BlogPost
```python
- title: CharField(300)
- slug: SlugField(unique=True)
- excerpt: TextField(500)
- content: TextField
- featured_image: URLField(blank=True)
- author: CharField(100, default='Partyfiy Team')
- category: CharField(100, blank=True)
- is_published: BooleanField(default=False)
- published_at: DateTimeField(null=True)
```

### FAQ
```python
- question: CharField(500)
- answer: TextField
- category: CharField(100, blank=True)
- order: IntegerField(default=0)
- is_active: BooleanField(default=True)
```

### Testimonial
```python
- client_name: CharField(200)
- client_title: CharField(200, blank=True)
- client_company: CharField(200, blank=True)
- client_image: URLField(blank=True)
- content: TextField
- rating: IntegerField(1-5)
- is_featured: BooleanField(default=False)
- order: IntegerField(default=0)
```

### ContactMessage
```python
- name: CharField(200)
- email: EmailField
- phone: CharField(20, blank=True)
- subject: CharField(300)
- message: TextField
- status: Choice(new, read, responded, archived)
- response_notes: TextField(blank=True)
- created_at: DateTimeField(auto_now_add=True)
```

### SiteSettings (Singleton)
```python
- contact_email: EmailField
- contact_phone: CharField(20, blank=True)
- contact_address: TextField(blank=True)
- facebook_url: URLField(blank=True)
- twitter_url: URLField(blank=True)
- instagram_url: URLField(blank=True)
- linkedin_url: URLField(blank=True)
- site_title: CharField(200)
- site_description: TextField(blank=True)
```

## API Pagination

List endpoints support pagination with default page size of 20 items:

```bash
# Get second page
curl http://localhost:8000/api/blog/?page=2
```

Response includes pagination info:
```json
{
  "count": 50,
  "next": "http://localhost:8000/api/blog/?page=2",
  "previous": null,
  "results": [...]
}
```

## Production Deployment Checklist

- [ ] Set `DEBUG = False`
- [ ] Update `SECRET_KEY` from environment variable
- [ ] Configure allowed hosts
- [ ] Set up email service (SMTP)
- [ ] Enable HTTPS with `SESSION_COOKIE_SECURE = True`
- [ ] Configure CORS for frontend domain
- [ ] Set up database (PostgreSQL recommended)
- [ ] Collect static files: `python manage.py collectstatic`
- [ ] Use production WSGI server (Gunicorn/uWSGI)
- [ ] Set up SSL certificate
- [ ] Configure backup strategy

## Troubleshooting

### Dashboard Access Denied
- Ensure user has `is_dashboard_user = True` or `is_staff = True`
- Check user is in active state

### Emails Not Sending
- Verify email settings in settings.py
- Check SMTP credentials
- Ensure less secure apps are enabled (for Gmail)
- Check email logs in console (DEBUG mode)

### API Returns 404
- Verify objects are published (for blog posts)
- Check SiteSettings is created and not empty
- Ensure CORS settings allow your frontend domain

## Support & Maintenance

For issues or questions:
1. Check Django and DRF documentation
2. Review model constraints and validations
3. Check database migrations are up-to-date
4. Verify environment variables are set correctly

## License

This CMS backend is built for Partyfiy. Use according to project requirements.

## Next Steps

1. **Customize email templates** for contact form notifications
2. **Add image upload** instead of just URLs
3. **Implement search** across all content types
4. **Add versioning** for content history
5. **Implement webhooks** for frontend real-time updates
6. **Add user roles** (Editor, Publisher, Admin)
7. **Create audit logs** for all changes
8. **Add rate limiting** to API endpoints
