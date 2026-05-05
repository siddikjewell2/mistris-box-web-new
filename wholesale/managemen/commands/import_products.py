import csv
from django.core.management.base import BaseCommand
from wholesale.models import Supplier, WholesaleProduct
from wholesale.utils.scraper import scrape_product_data

class Command(BaseCommand):
    help = 'Import products from CSV file containing URLs'
    
    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Path to CSV file with URLs')
    
    def handle(self, *args, **kwargs):
        csv_file = kwargs['csv_file']
        
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                url = row.get('url')
                if not url:
                    continue
                
                self.stdout.write(f"Processing: {url}")
                data = scrape_product_data(url)
                
                if data.get('success') and data['name'] != 'Unknown Product':
                    supplier, _ = Supplier.objects.get_or_create(
                        company_name="Auto Imported Supplier",
                        defaults={'city': 'Dhaka', 'phone': '01700000000', 'is_verified': True}
                    )
                    
                    from django.utils.text import slugify
                    base_slug = slugify(data['name'])
                    slug = base_slug
                    counter = 1
                    while WholesaleProduct.objects.filter(slug=slug).exists():
                        slug = f"{base_slug}-{counter}"
                        counter += 1
                    
                    product = WholesaleProduct.objects.create(
                        name=data['name'][:200],
                        slug=slug,
                        supplier=supplier,
                        description=data['description'],
                        short_description=data['description'][:300],
                        unit='pc',
                        moq=10,
                        tiered_prices={"1-99": data['price'], "100-499": data['price'] * 0.95, "500+": data['price'] * 0.90},
                        stock=100,
                        is_active=True,
                        source_url=url
                    )
                    self.stdout.write(self.style.SUCCESS(f'  -> Added: {product.name}'))
                else:
                    self.stdout.write(self.style.ERROR(f'  -> Failed: {url}'))