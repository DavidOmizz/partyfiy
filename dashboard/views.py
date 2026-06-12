from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from datetime import timedelta
from content.models import (
    Feature, PricingPlan, BlogPost, FAQ, Testimonial,
    ContactMessage, SiteSettings, PrivacyPolicy
)


def check_dashboard_access(user):
    """Check if user has access to dashboard."""
    return user.is_authenticated and (user.is_dashboard_user or user.is_staff)


@login_required(login_url='users:login')
def dashboard_overview(request):
    """Dashboard overview page."""
    if not check_dashboard_access(request.user):
        messages.error(request, 'Access denied.')
        return redirect('users:login')

    stats = {
        'total_features': Feature.objects.count(),
        'total_pricing': PricingPlan.objects.count(),
        'total_blog': BlogPost.objects.count(),
        'published_blog': BlogPost.objects.filter(is_published=True).count(),
        'total_faqs': FAQ.objects.count(),
        'total_testimonials': Testimonial.objects.count(),
        'new_messages': ContactMessage.objects.filter(status='new').count(),
        'recent_messages': ContactMessage.objects.all()[:5],
    }

    return render(request, 'dashboard/overview.html', stats)


# Features CRUD
@login_required(login_url='users:login')
def features_list(request):
    """List all features."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    features = Feature.objects.all().order_by('order', 'created_at')
    return render(request, 'dashboard/features/list.html', {'features': features})


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def feature_create(request):
    """Create a new feature."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    if request.method == 'POST':
        feature = Feature(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            icon=request.POST.get('icon'),
            order=request.POST.get('order', 0),
        )
        feature.save()
        messages.success(request, 'Feature created successfully!')
        return redirect('dashboard:features_list')

    return render(request, 'dashboard/features/form.html', {'action': 'Create'})


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def feature_edit(request, pk):
    """Edit a feature."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    feature = get_object_or_404(Feature, pk=pk)

    if request.method == 'POST':
        feature.title = request.POST.get('title')
        feature.description = request.POST.get('description')
        feature.icon = request.POST.get('icon')
        feature.order = request.POST.get('order', 0)
        feature.save()
        messages.success(request, 'Feature updated successfully!')
        return redirect('dashboard:features_list')

    return render(request, 'dashboard/features/form.html', {'feature': feature, 'action': 'Edit'})


@login_required(login_url='users:login')
def feature_delete(request, pk):
    """Delete a feature."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    feature = get_object_or_404(Feature, pk=pk)
    feature.delete()
    messages.success(request, 'Feature deleted successfully!')
    return redirect('dashboard:features_list')


# Pricing CRUD
@login_required(login_url='users:login')
def pricing_list(request):
    """List all pricing plans."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    plans = PricingPlan.objects.all().order_by('order', 'created_at')
    return render(request, 'dashboard/pricing/list.html', {'plans': plans})


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def pricing_create(request):
    """Create a new pricing plan."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    if request.method == 'POST':
        import json
        features = request.POST.get('features', '')
        try:
            features_list = [f.strip() for f in features.split('\n') if f.strip()]
        except:
            features_list = []

        plan = PricingPlan(
            name=request.POST.get('name'),
            plan_type=request.POST.get('plan_type'),
            price=request.POST.get('price'),
            currency=request.POST.get('currency'),
            billing_period=request.POST.get('billing_period'),
            features=features_list,
            description=request.POST.get('description'),
            is_popular=request.POST.get('is_popular') == 'on',
            order=request.POST.get('order', 0),
        )
        plan.save()
        messages.success(request, 'Pricing plan created successfully!')
        return redirect('dashboard:pricing_list')

    return render(request, 'dashboard/pricing/form.html', {
        'plan_types': PricingPlan.PLAN_TYPE_CHOICES,
        'action': 'Create'
    })


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def pricing_edit(request, pk):
    """Edit a pricing plan."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    plan = get_object_or_404(PricingPlan, pk=pk)

    if request.method == 'POST':
        plan.name = request.POST.get('name')
        plan.plan_type = request.POST.get('plan_type')
        plan.price = request.POST.get('price')
        plan.currency = request.POST.get('currency')
        plan.billing_period = request.POST.get('billing_period')
        
        features = request.POST.get('features', '')
        features_list = [f.strip() for f in features.split('\n') if f.strip()]
        plan.features = features_list
        
        plan.description = request.POST.get('description')
        plan.is_popular = request.POST.get('is_popular') == 'on'
        plan.order = request.POST.get('order', 0)
        plan.save()
        
        messages.success(request, 'Pricing plan updated successfully!')
        return redirect('dashboard:pricing_list')

    return render(request, 'dashboard/pricing/form.html', {
        'plan': plan,
        'plan_types': PricingPlan.PLAN_TYPE_CHOICES,
        'action': 'Edit'
    })


@login_required(login_url='users:login')
def pricing_delete(request, pk):
    """Delete a pricing plan."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    plan = get_object_or_404(PricingPlan, pk=pk)
    plan.delete()
    messages.success(request, 'Pricing plan deleted successfully!')
    return redirect('dashboard:pricing_list')


# Blog CRUD
@login_required(login_url='users:login')
def blog_list(request):
    """List all blog posts."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'dashboard/blog/list.html', {'posts': posts})


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def blog_create(request):
    """Create a new blog post."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    if request.method == 'POST':
        post = BlogPost(
            title=request.POST.get('title'),
            excerpt=request.POST.get('excerpt'),
            content=request.POST.get('content'),
            featured_image=request.POST.get('featured_image'),
            author=request.POST.get('author'),
            category=request.POST.get('category'),
            is_published=request.POST.get('is_published') == 'on',
        )
        if post.is_published:
            post.published_at = timezone.now()
        post.save()
        messages.success(request, 'Blog post created successfully!')
        return redirect('dashboard:blog_list')

    return render(request, 'dashboard/blog/form.html', {'action': 'Create'})


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def blog_edit(request, pk):
    """Edit a blog post."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    post = get_object_or_404(BlogPost, pk=pk)

    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.excerpt = request.POST.get('excerpt')
        post.content = request.POST.get('content')
        post.featured_image = request.POST.get('featured_image')
        post.author = request.POST.get('author')
        post.category = request.POST.get('category')
        
        was_published = post.is_published
        is_now_published = request.POST.get('is_published') == 'on'
        
        post.is_published = is_now_published
        if is_now_published and not was_published:
            post.published_at = timezone.now()
        elif not is_now_published:
            post.published_at = None
        
        post.save()
        messages.success(request, 'Blog post updated successfully!')
        return redirect('dashboard:blog_list')

    return render(request, 'dashboard/blog/form.html', {'post': post, 'action': 'Edit'})


@login_required(login_url='users:login')
def blog_delete(request, pk):
    """Delete a blog post."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    post = get_object_or_404(BlogPost, pk=pk)
    post.delete()
    messages.success(request, 'Blog post deleted successfully!')
    return redirect('dashboard:blog_list')


# FAQ CRUD
@login_required(login_url='users:login')
def faq_list(request):
    """List all FAQs."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    faqs = FAQ.objects.all().order_by('category', 'order')
    return render(request, 'dashboard/faq/list.html', {'faqs': faqs})


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def faq_create(request):
    """Create a new FAQ."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    if request.method == 'POST':
        faq = FAQ(
            question=request.POST.get('question'),
            answer=request.POST.get('answer'),
            category=request.POST.get('category'),
            order=request.POST.get('order', 0),
            is_active=request.POST.get('is_active') == 'on',
        )
        faq.save()
        messages.success(request, 'FAQ created successfully!')
        return redirect('dashboard:faq_list')

    return render(request, 'dashboard/faq/form.html', {'action': 'Create'})


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def faq_edit(request, pk):
    """Edit an FAQ."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    faq = get_object_or_404(FAQ, pk=pk)

    if request.method == 'POST':
        faq.question = request.POST.get('question')
        faq.answer = request.POST.get('answer')
        faq.category = request.POST.get('category')
        faq.order = request.POST.get('order', 0)
        faq.is_active = request.POST.get('is_active') == 'on'
        faq.save()
        messages.success(request, 'FAQ updated successfully!')
        return redirect('dashboard:faq_list')

    return render(request, 'dashboard/faq/form.html', {'faq': faq, 'action': 'Edit'})


@login_required(login_url='users:login')
def faq_delete(request, pk):
    """Delete an FAQ."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    faq = get_object_or_404(FAQ, pk=pk)
    faq.delete()
    messages.success(request, 'FAQ deleted successfully!')
    return redirect('dashboard:faq_list')


# Testimonials CRUD
@login_required(login_url='users:login')
def testimonial_list(request):
    """List all testimonials."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    testimonials = Testimonial.objects.all().order_by('-is_featured', 'order')
    return render(request, 'dashboard/testimonial/list.html', {'testimonials': testimonials})


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def testimonial_create(request):
    """Create a new testimonial."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    if request.method == 'POST':
        testimonial = Testimonial(
            client_name=request.POST.get('client_name'),
            client_title=request.POST.get('client_title'),
            client_company=request.POST.get('client_company'),
            client_image=request.POST.get('client_image'),
            content=request.POST.get('content'),
            rating=request.POST.get('rating', 5),
            is_featured=request.POST.get('is_featured') == 'on',
            order=request.POST.get('order', 0),
        )
        testimonial.save()
        messages.success(request, 'Testimonial created successfully!')
        return redirect('dashboard:testimonial_list')

    return render(request, 'dashboard/testimonial/form.html', {
        'ratings': [(i, str(i)) for i in range(1, 6)],
        'action': 'Create'
    })


@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def testimonial_edit(request, pk):
    """Edit a testimonial."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    testimonial = get_object_or_404(Testimonial, pk=pk)

    if request.method == 'POST':
        testimonial.client_name = request.POST.get('client_name')
        testimonial.client_title = request.POST.get('client_title')
        testimonial.client_company = request.POST.get('client_company')
        testimonial.client_image = request.POST.get('client_image')
        testimonial.content = request.POST.get('content')
        testimonial.rating = request.POST.get('rating', 5)
        testimonial.is_featured = request.POST.get('is_featured') == 'on'
        testimonial.order = request.POST.get('order', 0)
        testimonial.save()
        messages.success(request, 'Testimonial updated successfully!')
        return redirect('dashboard:testimonial_list')

    return render(request, 'dashboard/testimonial/form.html', {
        'testimonial': testimonial,
        'ratings': [(i, str(i)) for i in range(1, 6)],
        'action': 'Edit'
    })


@login_required(login_url='users:login')
def testimonial_delete(request, pk):
    """Delete a testimonial."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    testimonial = get_object_or_404(Testimonial, pk=pk)
    testimonial.delete()
    messages.success(request, 'Testimonial deleted successfully!')
    return redirect('dashboard:testimonial_list')


# Contact Messages
@login_required(login_url='users:login')
def contact_messages_list(request):
    """List all contact messages."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    status_filter = request.GET.get('status')
    messages_qs = ContactMessage.objects.all().order_by('-created_at')

    if status_filter:
        messages_qs = messages_qs.filter(status=status_filter)

    return render(request, 'dashboard/contact/list.html', {
        'messages': messages_qs,
        'status_choices': ContactMessage.STATUS_CHOICES,
        'current_status': status_filter,
    })


@login_required(login_url='users:login')
def contact_message_detail(request, pk):
    """View contact message details."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    message = get_object_or_404(ContactMessage, pk=pk)
    
    if message.status == 'new':
        message.status = 'read'
        message.save()

    return render(request, 'dashboard/contact/detail.html', {'message': message})


@login_required(login_url='users:login')
@require_http_methods(['POST'])
def contact_message_update_status(request, pk):
    """Update contact message status."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    message = get_object_or_404(ContactMessage, pk=pk)
    status = request.POST.get('status')
    response_notes = request.POST.get('response_notes', '')

    if status in dict(ContactMessage.STATUS_CHOICES):
        message.status = status
        message.response_notes = response_notes
        message.save()
        messages.success(request, 'Message status updated!')

    return redirect('dashboard:contact_message_detail', pk=pk)


# Site Settings
@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def site_settings(request):
    """Manage site settings."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    settings_obj = SiteSettings.get_settings()

    if request.method == 'POST':
        settings_obj.contact_email = request.POST.get('contact_email')
        settings_obj.contact_phone = request.POST.get('contact_phone')
        settings_obj.contact_address = request.POST.get('contact_address')
        settings_obj.facebook_url = request.POST.get('facebook_url')
        settings_obj.twitter_url = request.POST.get('twitter_url')
        settings_obj.instagram_url = request.POST.get('instagram_url')
        settings_obj.linkedin_url = request.POST.get('linkedin_url')
        settings_obj.site_title = request.POST.get('site_title')
        settings_obj.site_description = request.POST.get('site_description')
        settings_obj.save()
        messages.success(request, 'Site settings updated successfully!')
        return redirect('dashboard:site_settings')

    return render(request, 'dashboard/settings/site_settings.html', {'settings': settings_obj})


# Privacy Policy
@login_required(login_url='users:login')
@require_http_methods(['GET', 'POST'])
def privacy_policy_edit(request):
    """Edit privacy policy."""
    if not check_dashboard_access(request.user):
        return redirect('users:login')

    policy = PrivacyPolicy.get_policy()
    
    if policy is None:
        policy = PrivacyPolicy(title='Privacy Policy')

    if request.method == 'POST':
        policy.title = request.POST.get('title')
        policy.content = request.POST.get('content')
        policy.effective_date = request.POST.get('effective_date')
        policy.save()
        messages.success(request, 'Privacy policy updated successfully!')
        return redirect('dashboard:privacy_policy_edit')

    return render(request, 'dashboard/settings/privacy_policy.html', {'policy': policy})
