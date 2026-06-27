from django.core.management.base import BaseCommand
from book.models import Book
from faker import Faker
import random

class Command(BaseCommand):
    help = 'Seed database with fake Book data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--total',
            type=int,
            default=1000,
            help='Number of books to create'
        )

    def handle(self, *args, **kwargs):
        total = kwargs['total']
        faker = Faker()

        genres = [choice[0] for choice in Book.GENRE_CHOICES]
        books = []

        for _ in range(total):
            books.append(
                Book(
                    title=faker.sentence(nb_words=4),
                    author=faker.name(),
                    description=faker.paragraph(nb_sentences=5),
                    genre=random.choice(genres),
                    isbn=faker.unique.isbn13().replace('-', ''),
                    publication_date=faker.date_between(
                        start_date='-20y',
                        end_date='today'
                    ),
                    average_rating=round(random.uniform(0, 5), 2)
                )
            )

        Book.objects.bulk_create(books)

        self.stdout.write(
            self.style.SUCCESS(f'✅ Successfully created {total} books')
        )
