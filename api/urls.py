from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'features', views.FeatureViewSet, basename='feature')
router.register(r'pricing', views.PricingPlanViewSet, basename='pricing')
router.register(r'blog', views.BlogPostViewSet, basename='blog')
router.register(r'faqs', views.FAQViewSet, basename='faq')
router.register(r'testimonials', views.TestimonialViewSet, basename='testimonial')

urlpatterns = [
    path('', include(router.urls)),
    path('site-settings/', views.site_settings_view, name='site-settings'),
    path('privacy-policy/', views.privacy_policy_view, name='privacy-policy'),
    path('contact/', views.contact_message_create, name='contact'),
]
