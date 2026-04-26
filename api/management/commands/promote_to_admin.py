from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from api.models import Company

class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument('username', type=str)

    def handle(self, *args, **kwargs):
        username = kwargs['username']
        try:
            target_user = User.objects.get(username=username)
            company_profile = target_user.company
            company_profile.role = Company.Role.ADMIN
            company_profile.save()
            self.stdout.write(self.style.SUCCESS(f'Promoted {username} to admin role.'))
        except (User.DoesNotExist, Company.DoesNotExist) as error:
            self.stderr.write(self.style.ERROR(f'Could not promote user: {str(error)}'))
