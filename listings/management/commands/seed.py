from django.core.management.base import BaseCommand
from listings.models import Listing
import random


class Command(BaseCommand):
    help = 'Seed the database with sample listings data'

    def handle(self, *args, **kwargs):
        sample_listings = [
            {
                "title": "Beachside Resort",
                "description": "Beautiful resort with ocean view and private beach.",
                "location": "Mombasa, Kenya",
                "price_per_night": 120.00
            },
            {
                "title": "Mountain Cabin",
                "description": "Cozy cabin in the mountains, perfect for a quiet retreat.",
                "location": "Mt. Kenya",
                "price_per_night": 80.00
            },
            {
                "title": "City Apartment",
                "description": "Modern apartment in the heart of the city.",
                "location": "Nairobi, Kenya",
                "price_per_night": 100.00
            },
            {
                "title": "Safari Lodge",
                "description": "Luxury lodge with daily safari tours.",
                "location": "Maasai Mara, Kenya",
                "price_per_night": 200.00
            },
        ]

        for data in sample_listings:
            listing, created = Listing.objects.get_or_create(
                title=data["title"],
                defaults=data
            )

            if created:
                self.stdout.write(self.style.SUCCESS(
                    f"Created listing: {listing.title}"
                ))
            else:
                self.stdout.write(
                    f"Listing already exists: {listing.title}"
                )

        self.stdout.write(self.style.SUCCESS("Seeding completed successfully!"))
