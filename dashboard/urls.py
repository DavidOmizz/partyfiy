from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    # Dashboard Overview
    path('', views.dashboard_overview, name='dashboard_overview'),

    # Features
    path('features/', views.features_list, name='features_list'),
    path('features/create/', views.feature_create, name='feature_create'),
    path('features/<int:pk>/edit/', views.feature_edit, name='feature_edit'),
    path('features/<int:pk>/delete/', views.feature_delete, name='feature_delete'),

    # Pricing
    path('pricing/', views.pricing_list, name='pricing_list'),
    path('pricing/create/', views.pricing_create, name='pricing_create'),
    path('pricing/<int:pk>/edit/', views.pricing_edit, name='pricing_edit'),
    path('pricing/<int:pk>/delete/', views.pricing_delete, name='pricing_delete'),

    # Blog
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/create/', views.blog_create, name='blog_create'),
    path('blog/<int:pk>/edit/', views.blog_edit, name='blog_edit'),
    path('blog/<int:pk>/delete/', views.blog_delete, name='blog_delete'),

    # FAQ
    path('faq/', views.faq_list, name='faq_list'),
    path('faq/create/', views.faq_create, name='faq_create'),
    path('faq/<int:pk>/edit/', views.faq_edit, name='faq_edit'),
    path('faq/<int:pk>/delete/', views.faq_delete, name='faq_delete'),

    # Testimonials
    path('testimonials/', views.testimonial_list, name='testimonial_list'),
    path('testimonials/create/', views.testimonial_create, name='testimonial_create'),
    path('testimonials/<int:pk>/edit/', views.testimonial_edit, name='testimonial_edit'),
    path('testimonials/<int:pk>/delete/', views.testimonial_delete, name='testimonial_delete'),

    # Contact Messages
    path('contact/', views.contact_messages_list, name='contact_messages_list'),
    path('contact/<int:pk>/', views.contact_message_detail, name='contact_message_detail'),
    path('contact/<int:pk>/update-status/', views.contact_message_update_status, name='contact_message_update_status'),

    # Settings
    path('settings/site/', views.site_settings, name='site_settings'),
    path('settings/privacy-policy/', views.privacy_policy_edit, name='privacy_policy_edit'),
]
