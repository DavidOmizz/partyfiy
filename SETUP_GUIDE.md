# Django CMS Backend - Setup & Testing Guide

## Quick Start

### 1. Install Dependencies
```bash
cd partyfiy
source venv/bin/activate  # On Windows: venv\Scripts\Activate.ps1
pip install djangorestframework django-cors-headers
```

### 2. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser
```bash
python manage.py createsuperuser
# Follow prompts
```

### 4. Grant Dashboard Access
```bash
python manage.py shell
from users.models import CustomUser
user = CustomUser.objects.get(username='your_username')
user.is_dashboard_user = True
user.save()
exit()
```

### 5. Create Site Settings
```bash
python manage.py shell
from content.models import SiteSettings
SiteSettings.objects.create(
    contact_email='info@partyfiy.com',
    site_title='Partyfiy'
)
exit()
```

### 6. Run Development Server
```bash
python manage.py runserver
```

**Access Dashboard:** `http://localhost:8000/dashboard/`
**Login:** Use your superuser credentials

---

## Testing the System

### Dashboard Access
1. Navigate to `http://localhost:8000/auth/login/`
2. Enter superuser credentials
3. You'll see the dashboard overview with stats

### Creating Sample Content via Dashboard

#### Create a Feature
1. Go to Dashboard → Features
2. Click "+ Create Feature"
3. Fill in:
   - Title: "Fast Booking"
   - Description: "Book your party in seconds with our easy interface"
   - Icon: "⚡"
   - Order: 1
4. Click "Create Feature"

#### Create a Pricing Plan
1. Go to Dashboard → Pricing
2. Click "+ Create Plan"
3. Fill in:
   - Name: "Basic Plan"
   - Type: "basic"
   - Price: 29.99
   - Currency: USD
   - Billing Period: month
   - Features (one per line):
     ```
     Up to 50 guests
     Basic customization
     Email support
     ```
   - Is Popular: unchecked
4. Click "Create Plan"

#### Create a Blog Post
1. Go to Dashboard → Blog
2. Click "+ Create Post"
3. Fill in:
   - Title: "How to Plan the Perfect Party"
   - Excerpt: "Tips and tricks for planning your dream event"
   - Content: "Write your full article here..."
   - Author: "Partyfiy Team"
   - Category: "Tips"
   - Check "Publish this post"
4. Click "Create Post"

#### Add FAQ
1. Go to Dashboard → FAQ
2. Click "+ Create FAQ"
3. Fill in:
   - Question: "How far in advance should I book?"
   - Answer: "We recommend booking at least 2 weeks in advance."
   - Category: "Booking"
   - Order: 1
4. Click "Create FAQ"

#### Add Testimonial
1. Go to Dashboard → Testimonials
2. Click "+ Create Testimonial"
3. Fill in:
   - Client Name: "Sarah Johnson"
   - Company: "Tech Startup Inc"
   - Content: "Partyfiy made our company party amazing!"
   - Rating: 5
   - Is Featured: checked
4. Click "Create Testimonial"

---

## Testing the REST API

### Using curl

#### Get Site Settings
```bash
curl http://localhost:8000/api/site-settings/
```

Expected output:
```json
{
  "contact_email": "info@partyfiy.com",
  "contact_phone": "",
  "contact_address": "",
  "site_title": "Partyfiy",
  "site_description": ""
}
```

#### Get Features
```bash
curl http://localhost:8000/api/features/
```

Expected output:
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Fast Booking",
      "description": "Book your party in seconds with our easy interface",
      "icon": "⚡",
      "order": 1
    }
  ]
}
```

#### Get Pricing Plans
```bash
curl http://localhost:8000/api/pricing/
```

#### Get Published Blog Posts
```bash
curl http://localhost:8000/api/blog/
```

#### Get Specific Blog Post
```bash
curl http://localhost:8000/api/blog/how-to-plan-the-perfect-party/
```

#### Get FAQs
```bash
curl http://localhost:8000/api/faqs/
```

#### Get Testimonials
```bash
curl http://localhost:8000/api/testimonials/
```

#### Get Privacy Policy
```bash
curl http://localhost:8000/api/privacy-policy/
```

#### Submit Contact Form
```bash
curl -X POST http://localhost:8000/api/contact/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "subject": "Inquiry",
    "message": "I would like to inquire about your services"
  }'
```

Expected response:
```json
{
  "message": "Contact message submitted successfully"
}
```

---

## Dashboard Features Checklist

### Overview Page
- [x] Display total counts of all content types
- [x] Show new contact messages
- [x] Display recent messages

### Features Management
- [x] List all features with order
- [x] Create new feature
- [x] Edit existing feature
- [x] Delete feature

### Pricing Management
- [x] List all pricing plans
- [x] Create pricing plan with features list
- [x] Mark plan as popular
- [x] Edit pricing plan
- [x] Delete pricing plan

### Blog Management
- [x] List all blog posts with status
- [x] Create new blog post
- [x] Publish/unpublish posts
- [x] Edit blog post
- [x] Delete blog post
- [x] Auto-generate slug from title

### FAQ Management
- [x] List all FAQs by category
- [x] Create new FAQ
- [x] Enable/disable FAQs
- [x] Edit FAQ
- [x] Delete FAQ

### Testimonials
- [x] List all testimonials
- [x] Create testimonial with rating
- [x] Mark as featured
- [x] Edit testimonial
- [x] Delete testimonial

### Contact Messages
- [x] List all contact submissions
- [x] Filter by status
- [x] View message details
- [x] Update status
- [x] Add response notes

### Site Settings
- [x] Edit contact information
- [x] Manage social media links
- [x] Update site title and description

### Privacy Policy
- [x] Edit privacy policy content
- [x] Set effective date
- [x] Auto-track last updated

---

## Production Deployment

### Environment Variables Setup
Create a `.env` file:
```
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost/dbname
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Settings Checklist
- [ ] Set `DEBUG = False`
- [ ] Configure database (PostgreSQL recommended)
- [ ] Set up email service
- [ ] Configure ALLOWED_HOSTS
- [ ] Set SECRET_KEY from environment
- [ ] Enable HTTPS (SESSION_COOKIE_SECURE = True)
- [ ] Configure CORS for frontend domain
- [ ] Collect static files: `python manage.py collectstatic`
- [ ] Use production WSGI server (Gunicorn)

### Deployment Commands
```bash
# Collect static files
python manage.py collectstatic --noinput

# Run with Gunicorn
gunicorn partyfiy.wsgi:application --bind 0.0.0.0:8000
```

---

## Troubleshooting

### Issue: Dashboard shows "Access denied"
**Solution:** User must have `is_dashboard_user = True` or `is_staff = True`
```bash
python manage.py shell
from users.models import CustomUser
user = CustomUser.objects.get(username='your_user')
user.is_dashboard_user = True
user.save()
```

### Issue: Emails not sending
**Solution:** Check email settings in `settings.py` and verify SMTP credentials
```python
# For Gmail, enable "Less secure app access"
# Or use app-specific password
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### Issue: API returns 404 for blog posts
**Solution:** Blog posts must be published first
- Go to Dashboard → Blog
- Edit the post
- Check "Publish this post"
- Save

### Issue: SiteSettings not found
**Solution:** Create the singleton instance:
```bash
python manage.py shell
from content.models import SiteSettings
SiteSettings.objects.create(
    contact_email='info@partyfiy.com',
    site_title='Partyfiy'
)
```

---

## API Rate Limiting (Future Enhancement)

Currently no rate limiting is implemented. For production, add:
```bash
pip install djangorestframework-simplejwt
```

---

## Security Notes

1. **CORS Configuration**: Update `CORS_ALLOWED_ORIGINS` with your PHP frontend domain
2. **CSRF Protection**: Enabled by default for forms
3. **Password Security**: Uses Django's password hashing
4. **Email Security**: Use environment variables for credentials
5. **Database**: Use PostgreSQL for production (not SQLite)

---

## Support & Resources

- Django Documentation: https://docs.djangoproject.com/
- Django REST Framework: https://www.django-rest-framework.org/
- Django CORS Headers: https://github.com/adamchainz/django-cors-headers

---

## Next Steps for Enhancement

1. **Image Upload**: Replace URL fields with file upload
2. **Real-time Updates**: Add WebSocket support
3. **Search**: Implement full-text search across content
4. **Caching**: Add Redis caching for API responses
5. **Analytics**: Track content views and engagement
6. **Versioning**: Implement content versioning
7. **Audit Logs**: Track all changes by user
8. **User Roles**: Add Editor, Publisher, Admin roles
9. **Scheduled Publishing**: Auto-publish at specific dates
10. **API Documentation**: Add Swagger/OpenAPI docs

