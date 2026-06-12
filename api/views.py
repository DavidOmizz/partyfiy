from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings
from content.models import (
    Feature, PricingPlan, BlogPost, FAQ, Testimonial,
    ContactMessage, SiteSettings, PrivacyPolicy
)
from .serializers import (
    FeatureSerializer, PricingPlanSerializer, BlogPostSerializer,
    FAQSerializer, TestimonialSerializer, ContactMessageSerializer,
    SiteSettingsSerializer, PrivacyPolicySerializer
)


class FeatureViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for retrieving features."""
    queryset = Feature.objects.all()
    serializer_class = FeatureSerializer
    ordering = ['order', 'created_at']


class PricingPlanViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for retrieving pricing plans."""
    queryset = PricingPlan.objects.all()
    serializer_class = PricingPlanSerializer
    ordering = ['order', 'created_at']


class BlogPostViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for retrieving published blog posts."""
    queryset = BlogPost.objects.filter(is_published=True)
    serializer_class = BlogPostSerializer
    lookup_field = 'slug'
    ordering = ['-published_at', '-created_at']

    def get_object(self):
        queryset = self.get_queryset()
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        slug = self.kwargs[lookup_url_kwarg]
        return queryset.get(slug=slug)


class FAQViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for retrieving FAQs."""
    queryset = FAQ.objects.filter(is_active=True)
    serializer_class = FAQSerializer
    ordering = ['category', 'order', 'created_at']


class TestimonialViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for retrieving testimonials."""
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer
    ordering = ['-is_featured', 'order', '-created_at']


@api_view(['GET'])
def site_settings_view(request):
    """API endpoint for retrieving site settings."""
    settings_obj = SiteSettings.get_settings()
    serializer = SiteSettingsSerializer(settings_obj)
    return Response(serializer.data)


@api_view(['GET'])
def privacy_policy_view(request):
    """API endpoint for retrieving privacy policy."""
    policy = PrivacyPolicy.get_policy()
    if not policy:
        return Response({'detail': 'Privacy policy not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = PrivacyPolicySerializer(policy)
    return Response(serializer.data)


@api_view(['POST'])
def contact_message_create(request):
    """API endpoint for submitting contact form."""
    serializer = ContactMessageSerializer(data=request.data)
    if serializer.is_valid():
        contact_message = serializer.save()

        try:
            send_mail(
                subject=f"New Contact Form Submission: {contact_message.subject}",
                message=f"""
New message from {contact_message.name} ({contact_message.email})\nPhone: {contact_message.phone or 'Not provided'}\n\nMessage:\n{contact_message.message}
                """,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.EMAIL_HOST_USER or 'info@partyfiy.com'],
                fail_silently=True,
            )
        except Exception as e:
            print(f"Error sending email: {e}")

        return Response(
            {'message': 'Contact message submitted successfully'},
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
