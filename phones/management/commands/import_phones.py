from django.core.management.base import BaseCommand
from django.conf import settings
import csv
from pathlib import Path
from phones.models import Phone
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Import phones from CSV file'

    def handle(self, *args, **options):
        csv_file_path = Path(settings.BASE_DIR) / 'phones.csv'
        with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile, delimiter=';')
            for row in reader:
                phone, created = Phone.objects.update_or_create(
                    id=row['id'],
                    defaults={
                        'name': row['name'],
                        'image': row['image'],
                        'price': float(row['price']),
                        'release_date': row['release_date'],
                        'lte_exists': row['lte_exists'] == 'True',
                        'slug': slugify(row['name'])
                    }
                )
                status = "Created" if created else "Updated"
                self.stdout.write(f'{status}: {phone.name}')
        self.stdout.write(self.style.SUCCESS('All phones imported successfully.'))