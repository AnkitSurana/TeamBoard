import secrets
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Company

@receiver(post_save, sender=User)
def create_company_profile(sender, instance, created, **kwargs):
    is_new_user = created or (hasattr(instance, '_state') and instance._state.adding)
    
    if is_new_user and not hasattr(instance, 'company'):
        Company.objects.get_or_create(
            user=instance,
            defaults={
                'company_name': instance.username,
                'api_key': secrets.token_urlsafe(32)
            }
        )
