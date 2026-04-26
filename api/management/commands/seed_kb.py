from django.core.management.base import BaseCommand
from api.models import KBEntry

class Command(BaseCommand):
    help = 'Seed the Knowledge Base with initial entries'

    def handle(self, *args, **kwargs):
        entries = [
            {
                "question": "What is select_related in Django ORM?",
                "answer": "select_related performs a SQL JOIN and fetches all related data in a single query. It is used for one-to-one and foreign key relationships.",
                "category": KBEntry.Category.DATABASE
            },
            {
                "question": "How does transaction.atomic() work?",
                "answer": "transaction.atomic guarantees that a block of database operations either all succeed or all fail together. It ensures data integrity.",
                "category": KBEntry.Category.DATABASE
            },
            {
                "question": "What is a JWT token?",
                "answer": "JSON Web Token (JWT) is a compact, URL-safe means of representing claims to be transferred between two parties. It is commonly used for authentication.",
                "category": KBEntry.Category.API
            },
            {
                "question": "When should I use Q objects?",
                "answer": "Q objects are used to construct complex queries with OR, AND, and NOT logic in Django filters.",
                "category": KBEntry.Category.DATABASE
            },
            {
                "question": "What are signals in Django?",
                "answer": "Signals are a way to allow decoupled applications to get notified when certain actions occur elsewhere in the framework, like post_save.",
                "category": KBEntry.Category.FRAMEWORK
            },
            {
                "question": "How do I deploy to AWS?",
                "answer": "Deployment typically involves using services like EC2 for compute, RDS for database, and S3 for static files.",
                "category": KBEntry.Category.CLOUD
            },
            {
                "question": "What is Docker?",
                "answer": "Docker is a platform for developing, shipping, and running applications in containers for consistency across environments.",
                "category": KBEntry.Category.GENERAL
            },
            {
                "question": "How to handle prefetching in Django?",
                "answer": "use prefetch_related for many-to-many or reverse foreign key relationships to reduce the number of queries.",
                "category": KBEntry.Category.DATABASE
            },
            {
                "question": "What is DRF?",
                "answer": "Django Rest Framework is a powerful and flexible toolkit for building Web APIs in Django.",
                "category": KBEntry.Category.FRAMEWORK
            },
            {
                "question": "How to generate an API key in Python?",
                "answer": "You can use secrets.token_urlsafe() for generating secure random strings suitable for API keys.",
                "category": KBEntry.Category.API
            }
        ]

        for entry in entries:
            KBEntry.objects.get_or_create(
                question=entry['question'],
                defaults={'answer': entry['answer'], 'category': entry['category']}
            )
        
        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {len(entries)} KB entries.'))
