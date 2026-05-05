import csv
from django.core.management.base import BaseCommand
from boxes.models import MysteryBox

class Command(BaseCommand):
    help = 'Import boxes from CSV file'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str)

    def handle(self, *args, **kwargs):
        with open(kwargs['csv_file'], 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                box, created = MysteryBox.objects.update_or_create(
                    slug=row['slug'],
                    defaults={
                        'name': row['name'],
                        'price': row['price'],
                        'items_count': row['items_count'],
                        'description': row['description'],
                        'possible_items': eval(row['possible_items']),
                        'is_active': row['is_active'] == 'TRUE',
                        'stock': row['stock'],
                    }
                )
                self.stdout.write(f"{'Added' if created else 'Updated'}: {box.name}")