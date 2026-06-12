# Quick Reference - Django CMS Backend

## 🚀 One-Minute Setup

```bash
cd partyfiy
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Then:**
- Login: `http://localhost:8000/auth/login/`
- Dashboard: `http://localhost:8000/dashboard/`
- API: `http://localhost:8000/api/`

---

## 📍 Key Locations

| What | Where |
|------|-------|
| Settings | `partyfiy/settings.py` |
| URL Routes | `partyfiy/urls.py` |
| Models | `content/models.py` |
| API Views | `api/views.py` |
| Dashboard Views | `dashboard/views.py` |
| Templates | `templates/dashboard/` |
| Database | `db.sqlite3` |

---

## 🔐 Admin Credentials

**Create superuser:**
```bash
python manage.py createsuperuser
```

**Make user dashboard admin:**
```bash
python manage.py shell
from users.models import CustomUser
user = CustomUser.objects.get(username='admin')
user.is_dashboard_user = True
user.save()
```

---

## 📊 Data Models

```python
Feature
├── title, description, icon, order
├── Auto: created_at, updated_at

PricingPlan
├── name, plan_type, price, currency, billing_period
├── features (JSON), is_popular, order
├── Auto: created_at, updated_at

BlogPost
├── title, slug (auto), excerpt, content
├── featured_image, author, category
├── is_published, published_at
├── Auto: created_at, updated_at

FAQ
├── question, answer, category, order
├── is_active
├── Auto: created_at, updated_at

Testimonial
├── client_name, client_title, client_company
├── client_image, content, rating (1-5)
├── is_featured, order
├── Auto: created_at, updated_at

ContactMessage
├── name, email, phone, subject, message
├── status (new/read/responded/archived)
├── response_notes
├── Auto: created_at, updated_at

SiteSettings (Singleton)
├── contact_email, contact_phone, contact_address
├── facebook_url, twitter_url, instagram_url, linkedin_url
├── site_title, site_description
├── Auto: updated_at

PrivacyPolicy
├── title, content, effective_date
├── Auto: last_updated
```

---

## 🔌 API Endpoints

```bash
# Features
GET /api/features/
GET /api/features/{id}/

# Pricing
GET /api/pricing/
GET /api/pricing/{id}/

# Blog (published only)
GET /api/blog/
GET /api/blog/{slug}/

# FAQ (active only)
GET /api/faqs/
GET /api/faqs/{id}/

# Testimonials
GET /api/testimonials/
GET /api/testimonials/{id}/

# Settings & Info
GET /api/site-settings/
GET /api/privacy-policy/

# Contact Form
POST /api/contact/
```

---

## 📑 Dashboard Routes

```
/dashboard/                              # Overview
/dashboard/features/                     # List
/dashboard/features/create/              # Create
/dashboard/features/<id>/edit/           # Edit
/dashboard/features/<id>/delete/         # Delete

/dashboard/pricing/                      # List
/dashboard/pricing/create/               # Create
/dashboard/pricing/<id>/edit/            # Edit
/dashboard/pricing/<id>/delete/          # Delete

/dashboard/blog/                         # List
/dashboard/blog/create/                  # Create
/dashboard/blog/<id>/edit/               # Edit
/dashboard/blog/<id>/delete/             # Delete

/dashboard/faq/                          # List
/dashboard/faq/create/                   # Create
/dashboard/faq/<id>/edit/                # Edit
/dashboard/faq/<id>/delete/              # Delete

/dashboard/testimonials/                 # List
/dashboard/testimonials/create/          # Create
/dashboard/testimonials/<id>/edit/       # Edit
/dashboard/testimonials/<id>/delete/     # Delete

/dashboard/contact/                      # List messages
/dashboard/contact/<id>/                 # View message
/dashboard/contact/<id>/update-status/   # Update status

/dashboard/settings/site/                # Site settings
/dashboard/settings/privacy-policy/      # Privacy policy

/auth/login/                             # Login
/auth/logout/                            # Logout
```

---

## 🧪 Test Commands

### Create Sample Data

```bash
python manage.py shell
```

```python
# Create Feature
from content.models import Feature
Feature.objects.create(
    title="Fast Booking",
    description="Book in seconds",
    icon="⚡",
    order=1
)

# Create Pricing Plan
from content.models import PricingPlan
PricingPlan.objects.create(
    name="Basic",
    plan_type="basic",
    price=29.99,
    features=["Feature 1", "Feature 2"],
    order=1
)

# Create Blog Post
from content.models import BlogPost
from django.utils import timezone
BlogPost.objects.create(
    title="My First Blog",
    excerpt="Short description",
    content="Full content here",
    author="Team",
    is_published=True,
    published_at=timezone.now()
)

# Create FAQ
from content.models import FAQ
FAQ.objects.create(
    question="How to book?",
    answer="Easy way to book",
    category="Booking"
)

# Create Testimonial
from content.models import Testimonial
Testimonial.objects.create(
    client_name="John Doe",
    client_company="Acme Inc",
    content="Great service!",
    rating=5
)

# Create Contact Message
from content.models import ContactMessage
ContactMessage.objects.create(
    name="Jane",
    email="jane@example.com",
    subject="Inquiry",
    message="I have a question"
)
```

### Test API

```bash
# Get all features
curl http://localhost:8000/api/features/

# Get pricing plans
curl http://localhost:8000/api/pricing/

# Get blog posts
curl http://localhost:8000/api/blog/

# Get FAQs
curl http://localhost:8000/api/faqs/

# Get testimonials
curl http://localhost:8000/api/testimonials/

# Get site settings
curl http://localhost:8000/api/site-settings/

# Submit contact form
curl -X POST http://localhost:8000/api/contact/ \
  -H "Content-Type: application/json" \
  -d '{
    "name":"John",
    "email":"john@example.com",
    "subject":"Test",
    "message":"Test message"
  }'
```

---

## ⚙️ Configuration

### Enable Email (in settings.py)

```python
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'app-password'
DEFAULT_FROM_EMAIL = 'noreply@partyfiy.com'
```

### Configure CORS

```python
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
    "https://www.yourdomain.com"
]
```

### Database Switch to PostgreSQL

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'partyfiy_db',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

## 🐛 Common Issues & Solutions

### "Access Denied" on Dashboard
```bash
python manage.py shell
from users.models import CustomUser
user = CustomUser.objects.get(username='admin')
user.is_dashboard_user = True
user.save()
```

### Blog posts not showing in API
- Make sure they're published (toggle in dashboard)
- Check `is_published=True`

### Emails not sending
- Check email settings in settings.py
- Verify SMTP credentials
- For Gmail: enable "Less secure apps"

### SiteSettings error
```bash
python manage.py shell
from content.models import SiteSettings
if not SiteSettings.objects.exists():
    SiteSettings.objects.create(contact_email='info@partyfiy.com')
```

---

## 📈 Performance Tips

1. **Cache site settings:**
   ```python
   from django.views.decorators.cache import cache_page
   @cache_page(60 * 5)  # 5 minutes
   def site_settings_view(request):
       ...
   ```

2. **Paginate large lists:**
   - Already implemented (20 per page)
   - Customize: `REST_FRAMEWORK['PAGE_SIZE']`

3. **Use PostgreSQL for production**
   - Better for large datasets
   - Better concurrency

4. **Add Redis caching:**
   ```bash
   pip install django-redis
   ```

---

## 📱 Frontend Integration (PHP)

### Get all features:
```php
$response = file_get_contents('http://localhost:8000/api/features/');
$features = json_decode($response, true)['results'];
foreach ($features as $feature) {
    echo $feature['title'];
}
```

### Get published blog posts:
```php
$response = file_get_contents('http://localhost:8000/api/blog/');
$posts = json_decode($response, true)['results'];
```

### Submit contact form:
```php
$data = array(
    'name' => $_POST['name'],
    'email' => $_POST['email'],
    'subject' => $_POST['subject'],
    'message' => $_POST['message']
);

$options = array(
    'http' => array(
        'header' => "Content-type: application/json\r\n",
        'method' => 'POST',
        'content' => json_encode($data)
    )
);

$context = stream_context_create($options);
$result = file_get_contents('http://localhost:8000/api/contact/', false, $context);
```

---

## 🚀 Production Deployment

```bash
# 1. Install Gunicorn
pip install gunicorn

# 2. Collect static files
python manage.py collectstatic --noinput

# 3. Run with Gunicorn
gunicorn partyfiy.wsgi:application --bind 0.0.0.0:8000 --workers 4

# 4. Use Nginx as reverse proxy
# 5. Enable SSL with Let's Encrypt
# 6. Set DEBUG=False in settings
```

---

## 📚 Files Reference

| File | Purpose |
|------|---------|
| `README.md` | Complete documentation |
| `SETUP_GUIDE.md` | Step-by-step setup |
| `API_DOCUMENTATION.md` | API reference |
| `IMPLEMENTATION_SUMMARY.md` | Project overview |
| `.env.example` | Environment template |
| `requirements.txt` | Dependencies |
| `production_settings_example.py` | Production config |

---

## ✅ Checklist Before Going Live

- [ ] Change SECRET_KEY
- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Set up database (PostgreSQL)
- [ ] Configure email service
- [ ] Update CORS_ALLOWED_ORIGINS
- [ ] Enable HTTPS
- [ ] Collect static files
- [ ] Run migrations
- [ ] Create superuser
- [ ] Test all endpoints
- [ ] Test dashboard CRUD
- [ ] Deploy with Gunicorn
- [ ] Set up Nginx reverse proxy
- [ ] Enable SSL certificate

---

## 🎯 Key Features

✅ 8 Database Models
✅ Custom Admin Dashboard (no Django admin)
✅ 9 REST API Endpoints
✅ Email Notifications
✅ User Authentication
✅ CRUD Operations
✅ Pagination Support
✅ CORS Configuration
✅ Security Features
✅ Complete Documentation

---

**Ready to go live! 🚀**

