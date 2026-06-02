import os
import django
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from store.models import Category, Product

# Clear existing products and categories
Product.objects.all().delete()
Category.objects.all().delete()

# Categories
categories_data = [
    {'name': 'Electronics', 'slug': 'electronics'},
    {'name': 'Clothing', 'slug': 'clothing'},
    {'name': 'Home & Kitchen', 'slug': 'home-kitchen'},
    {'name': 'Sports & Fitness', 'slug': 'sports-fitness'},
    {'name': 'Books', 'slug': 'books'},
    {'name': 'Beauty & Health', 'slug': 'beauty-health'},
    {'name': 'Toys & Games', 'slug': 'toys-games'},
]

cats = {}
for c in categories_data:
    obj = Category.objects.create(name=c['name'], slug=c['slug'])
    cats[c['name']] = obj
    print(f"✅ Category: {c['name']}")

# Products
products_data = [
    # Electronics
    {'name': 'iPhone 15 Pro', 'slug': 'iphone-15-pro', 'category': 'Electronics', 'price': 999, 'original_price': 1199, 'stock': 15, 'description': 'Latest Apple iPhone with A17 Pro chip, 48MP camera, and titanium design.'},
    {'name': 'Samsung Galaxy S24', 'slug': 'samsung-galaxy-s24', 'category': 'Electronics', 'price': 849, 'original_price': 999, 'stock': 12, 'description': 'Samsung flagship with Snapdragon 8 Gen 3, 200MP camera, and AI features.'},
    {'name': 'MacBook Pro 14"', 'slug': 'macbook-pro-14', 'category': 'Electronics', 'price': 1999, 'original_price': 2399, 'stock': 8, 'description': 'Apple MacBook Pro with M3 chip, 14-inch Liquid Retina display.'},
    {'name': 'AirPods Pro 2nd Gen', 'slug': 'airpods-pro-2', 'category': 'Electronics', 'price': 249, 'original_price': 299, 'stock': 25, 'description': 'Active noise cancellation, spatial audio, and up to 30 hours battery life.'},
    {'name': 'iPad Air 5th Gen', 'slug': 'ipad-air-5', 'category': 'Electronics', 'price': 599, 'original_price': 749, 'stock': 10, 'description': 'Powerful iPad Air with M1 chip, 10.9-inch display, and 5G support.'},
    {'name': 'Sony WH-1000XM5', 'slug': 'sony-wh-1000xm5', 'category': 'Electronics', 'price': 349, 'original_price': 399, 'stock': 18, 'description': 'Industry-leading noise cancelling headphones with 30-hour battery life.'},
    {'name': 'Dell XPS 15 Laptop', 'slug': 'dell-xps-15', 'category': 'Electronics', 'price': 1799, 'original_price': 2099, 'stock': 6, 'description': 'Premium laptop with Intel Core i9, 32GB RAM, and OLED display.'},
    {'name': 'Samsung 4K Smart TV 55"', 'slug': 'samsung-4k-tv-55', 'category': 'Electronics', 'price': 799, 'original_price': 999, 'stock': 7, 'description': '55-inch 4K UHD Smart TV with HDR and built-in Alexa.'},
    {'name': 'GoPro Hero 12', 'slug': 'gopro-hero-12', 'category': 'Electronics', 'price': 399, 'original_price': 449, 'stock': 14, 'description': 'Waterproof action camera with 5.3K video and HyperSmooth 6.0.'},
    {'name': 'Apple Watch Series 9', 'slug': 'apple-watch-series-9', 'category': 'Electronics', 'price': 399, 'original_price': 499, 'stock': 20, 'description': 'Advanced smartwatch with health monitoring and S9 chip.'},

    # Clothing
    {'name': "Men's Classic T-Shirt", 'slug': 'mens-classic-tshirt', 'category': 'Clothing', 'price': 25, 'original_price': 35, 'stock': 50, 'description': '100% cotton classic fit t-shirt available in multiple colors.'},
    {'name': "Women's Floral Dress", 'slug': 'womens-floral-dress', 'category': 'Clothing', 'price': 49, 'original_price': 69, 'stock': 30, 'description': 'Elegant floral print summer dress with breathable fabric.'},
    {'name': "Men's Slim Fit Jeans", 'slug': 'mens-slim-fit-jeans', 'category': 'Clothing', 'price': 59, 'original_price': 79, 'stock': 40, 'description': 'Modern slim fit jeans with stretch fabric for comfort.'},
    {'name': "Women's Running Shoes", 'slug': 'womens-running-shoes', 'category': 'Clothing', 'price': 89, 'original_price': 119, 'stock': 25, 'description': 'Lightweight running shoes with cushioned sole and breathable mesh.'},
    {'name': "Men's Leather Jacket", 'slug': 'mens-leather-jacket', 'category': 'Clothing', 'price': 199, 'original_price': 249, 'stock': 15, 'description': 'Genuine leather jacket with zip pockets and stylish design.'},
    {'name': "Women's Yoga Pants", 'slug': 'womens-yoga-pants', 'category': 'Clothing', 'price': 39, 'original_price': 55, 'stock': 45, 'description': 'High-waist yoga pants with 4-way stretch and moisture-wicking fabric.'},
    {'name': "Kids' Sneakers", 'slug': 'kids-sneakers', 'category': 'Clothing', 'price': 35, 'original_price': 49, 'stock': 35, 'description': 'Comfortable and durable sneakers for active kids.'},
    {'name': "Men's Formal Suit", 'slug': 'mens-formal-suit', 'category': 'Clothing', 'price': 299, 'original_price': 399, 'stock': 10, 'description': 'Slim fit formal suit perfect for business and special occasions.'},

    # Home & Kitchen
    {'name': 'Instant Pot Duo 7-in-1', 'slug': 'instant-pot-duo', 'category': 'Home & Kitchen', 'price': 89, 'original_price': 119, 'stock': 20, 'description': '7-in-1 electric pressure cooker with 6-quart capacity.'},
    {'name': 'Dyson V15 Vacuum', 'slug': 'dyson-v15-vacuum', 'category': 'Home & Kitchen', 'price': 699, 'original_price': 799, 'stock': 8, 'description': 'Cordless vacuum with laser dust detection and powerful suction.'},
    {'name': 'Nespresso Coffee Machine', 'slug': 'nespresso-coffee-machine', 'category': 'Home & Kitchen', 'price': 199, 'original_price': 249, 'stock': 12, 'description': 'Premium coffee machine with 19-bar pressure and fast heat-up.'},
    {'name': 'KitchenAid Stand Mixer', 'slug': 'kitchenaid-stand-mixer', 'category': 'Home & Kitchen', 'price': 349, 'original_price': 449, 'stock': 9, 'description': '5-quart tilt-head stand mixer with 10 speed settings.'},
    {'name': 'Air Purifier HEPA', 'slug': 'air-purifier-hepa', 'category': 'Home & Kitchen', 'price': 149, 'original_price': 199, 'stock': 15, 'description': 'True HEPA air purifier covering 500 sq ft with air quality monitor.'},
    {'name': 'Non-Stick Cookware Set', 'slug': 'non-stick-cookware-set', 'category': 'Home & Kitchen', 'price': 79, 'original_price': 109, 'stock': 20, 'description': '10-piece non-stick cookware set with glass lids.'},
    {'name': 'Smart Thermostat', 'slug': 'smart-thermostat', 'category': 'Home & Kitchen', 'price': 129, 'original_price': 179, 'stock': 11, 'description': 'WiFi-enabled smart thermostat with energy saving features.'},

    # Sports & Fitness
    {'name': 'Yoga Mat Premium', 'slug': 'yoga-mat-premium', 'category': 'Sports & Fitness', 'price': 45, 'original_price': 65, 'stock': 30, 'description': 'Extra thick non-slip yoga mat with carrying strap.'},
    {'name': 'Adjustable Dumbbells Set', 'slug': 'adjustable-dumbbells', 'category': 'Sports & Fitness', 'price': 299, 'original_price': 399, 'stock': 10, 'description': 'Space-saving adjustable dumbbells from 5 to 52.5 lbs.'},
    {'name': 'Treadmill Foldable', 'slug': 'treadmill-foldable', 'category': 'Sports & Fitness', 'price': 799, 'original_price': 999, 'stock': 5, 'description': 'Foldable treadmill with 12 programs and heart rate monitor.'},
    {'name': 'Resistance Bands Set', 'slug': 'resistance-bands-set', 'category': 'Sports & Fitness', 'price': 25, 'original_price': 35, 'stock': 50, 'description': 'Set of 5 resistance bands for full body workout.'},
    {'name': 'Cycling Helmet', 'slug': 'cycling-helmet', 'category': 'Sports & Fitness', 'price': 59, 'original_price': 79, 'stock': 22, 'description': 'Lightweight cycling helmet with ventilation and LED light.'},
    {'name': 'Protein Powder Whey', 'slug': 'protein-powder-whey', 'category': 'Sports & Fitness', 'price': 49, 'original_price': 69, 'stock': 35, 'description': '5lb whey protein powder with 25g protein per serving.'},

    # Books
    {'name': 'Atomic Habits', 'slug': 'atomic-habits', 'category': 'Books', 'price': 16, 'original_price': 25, 'stock': 40, 'description': 'An Easy & Proven Way to Build Good Habits & Break Bad Ones by James Clear.'},
    {'name': 'The Psychology of Money', 'slug': 'psychology-of-money', 'category': 'Books', 'price': 14, 'original_price': 20, 'stock': 35, 'description': 'Timeless lessons on wealth, greed, and happiness by Morgan Housel.'},
    {'name': 'Deep Work', 'slug': 'deep-work', 'category': 'Books', 'price': 15, 'original_price': 22, 'stock': 30, 'description': 'Rules for Focused Success in a Distracted World by Cal Newport.'},
    {'name': 'Rich Dad Poor Dad', 'slug': 'rich-dad-poor-dad', 'category': 'Books', 'price': 12, 'original_price': 18, 'stock': 45, 'description': 'What the Rich Teach Their Kids About Money by Robert Kiyosaki.'},
    {'name': 'Python Crash Course', 'slug': 'python-crash-course', 'category': 'Books', 'price': 29, 'original_price': 39, 'stock': 25, 'description': 'A Hands-On, Project-Based Introduction to Programming.'},

    # Beauty & Health
    {'name': 'Vitamin C Serum', 'slug': 'vitamin-c-serum', 'category': 'Beauty & Health', 'price': 29, 'original_price': 45, 'stock': 40, 'description': 'Brightening vitamin C serum with hyaluronic acid for glowing skin.'},
    {'name': 'Electric Toothbrush', 'slug': 'electric-toothbrush', 'category': 'Beauty & Health', 'price': 79, 'original_price': 99, 'stock': 20, 'description': 'Smart electric toothbrush with pressure sensor and 3 modes.'},
    {'name': 'Hair Dryer Dyson', 'slug': 'hair-dryer-dyson', 'category': 'Beauty & Health', 'price': 429, 'original_price': 499, 'stock': 10, 'description': 'Dyson Supersonic hair dryer with intelligent heat control.'},
    {'name': 'Sunscreen SPF 50', 'slug': 'sunscreen-spf-50', 'category': 'Beauty & Health', 'price': 19, 'original_price': 29, 'stock': 55, 'description': 'Lightweight daily sunscreen with SPF 50 and moisturizing formula.'},
    {'name': 'Multivitamin Daily', 'slug': 'multivitamin-daily', 'category': 'Beauty & Health', 'price': 24, 'original_price': 34, 'stock': 45, 'description': 'Complete daily multivitamin with 23 essential vitamins and minerals.'},

    # Toys & Games
    {'name': 'LEGO Star Wars Set', 'slug': 'lego-star-wars', 'category': 'Toys & Games', 'price': 79, 'original_price': 99, 'stock': 18, 'description': 'Build the Millennium Falcon with 1351 pieces. Ages 9+.'},
    {'name': 'PlayStation 5 Controller', 'slug': 'ps5-controller', 'category': 'Toys & Games', 'price': 69, 'original_price': 79, 'stock': 22, 'description': 'DualSense wireless controller with haptic feedback.'},
    {'name': 'Board Game Monopoly', 'slug': 'board-game-monopoly', 'category': 'Toys & Games', 'price': 29, 'original_price': 39, 'stock': 30, 'description': 'Classic Monopoly board game for 2-8 players. Ages 8+.'},
    {'name': 'Remote Control Car', 'slug': 'remote-control-car', 'category': 'Toys & Games', 'price': 49, 'original_price': 69, 'stock': 25, 'description': 'High-speed RC car with 4WD and 2.4GHz remote control.'},
    {'name': 'Puzzle 1000 Pieces', 'slug': 'puzzle-1000-pieces', 'category': 'Toys & Games', 'price': 19, 'original_price': 29, 'stock': 35, 'description': 'Beautiful landscape 1000-piece jigsaw puzzle for adults.'},
]

for p in products_data:
    Product.objects.create(
        name=p['name'],
        slug=p['slug'],
        category=cats[p['category']],
        price=p['price'],
        original_price=p['original_price'],
        stock=p['stock'],
        description=p['description'],
        available=True
    )
    print(f"✅ Product: {p['name']}")

print(f"\n🎉 Done! {len(products_data)} products added in {len(categories_data)} categories!")
