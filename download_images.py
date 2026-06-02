import os
import django
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from store.models import Product

# Make sure media/products folder exists
os.makedirs('media/products', exist_ok=True)

# Product slug → image URL (from Unsplash free images)
image_urls = {
    'iphone-15-pro': 'https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=400',
    'samsung-galaxy-s24': 'https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=400',
    'macbook-pro-14': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=400',
    'airpods-pro-2': 'https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?w=400',
    'ipad-air-5': 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=400',
    'sony-wh-1000xm5': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400',
    'dell-xps-15': 'https://images.unsplash.com/photo-1593642632559-0c6d3fc62b89?w=400',
    'samsung-4k-tv-55': 'https://images.unsplash.com/photo-1593305841991-05c297ba4575?w=400',
    'gopro-hero-12': 'https://images.unsplash.com/photo-1502920917128-1aa500764cbd?w=400',
    'apple-watch-series-9': 'https://images.unsplash.com/photo-1546868871-7041f2a55e12?w=400',
    'mens-classic-tshirt': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400',
    'womens-floral-dress': 'https://images.unsplash.com/photo-1496747611176-843222e1e57c?w=400',
    'mens-slim-fit-jeans': 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=400',
    'womens-running-shoes': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400',
    'mens-leather-jacket': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400',
    'womens-yoga-pants': 'https://images.unsplash.com/photo-1506629082955-511b1aa562c8?w=400',
    'kids-sneakers': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400',
    'mens-formal-suit': 'https://images.unsplash.com/photo-1507679799987-c73779587ccf?w=400',
    'instant-pot-duo': 'https://images.unsplash.com/photo-1585515320310-259814833e62?w=400',
    'dyson-v15-vacuum': 'https://images.unsplash.com/photo-1558317374-067fb5f30001?w=400',
    'nespresso-coffee-machine': 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400',
    'kitchenaid-stand-mixer': 'https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400',
    'air-purifier-hepa': 'https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=400',
    'non-stick-cookware-set': 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=400',
    'smart-thermostat': 'https://images.unsplash.com/photo-1567538096621-38d2284b23ff?w=400',
    'yoga-mat-premium': 'https://images.unsplash.com/photo-1601925228813-f5f99f9a8fc0?w=400',
    'adjustable-dumbbells': 'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=400',
    'treadmill-foldable': 'https://images.unsplash.com/photo-1538805060514-97d9cc17730c?w=400',
    'resistance-bands-set': 'https://images.unsplash.com/photo-1598289431512-b97b0917affc?w=400',
    'cycling-helmet': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400',
    'protein-powder-whey': 'https://images.unsplash.com/photo-1579722821273-0f6c7d44362f?w=400',
    'atomic-habits': 'https://images.unsplash.com/photo-1535398089889-dd807df1dfaa?w=400',
    'psychology-of-money': 'https://images.unsplash.com/photo-1553729459-efe14ef6055d?w=400',
    'deep-work': 'https://images.unsplash.com/photo-1456324504439-367cee3b3c32?w=400',
    'rich-dad-poor-dad': 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400',
    'python-crash-course': 'https://images.unsplash.com/photo-1515879218367-8466d910aaa4?w=400',
    'vitamin-c-serum': 'https://images.unsplash.com/photo-1571781926291-c477ebfd024b?w=400',
    'electric-toothbrush': 'https://images.unsplash.com/photo-1559591935-c1c3c0d8c8b5?w=400',
    'hair-dryer-dyson': 'https://images.unsplash.com/photo-1522338242992-e1a54906a8da?w=400',
    'sunscreen-spf-50': 'https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400',
    'multivitamin-daily': 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400',
    'lego-star-wars': 'https://images.unsplash.com/photo-1587654780291-39c9404d746b?w=400',
    'ps5-controller': 'https://images.unsplash.com/photo-1606144042614-b2417e99c4e3?w=400',
    'board-game-monopoly': 'https://images.unsplash.com/photo-1610890716171-6b1bb98ffd09?w=400',
    'remote-control-car': 'https://images.unsplash.com/photo-1558618047-f4e60c02ce94?w=400',
    'puzzle-1000-pieces': 'https://images.unsplash.com/photo-1611996575749-79a3a250f948?w=400',
}

headers = {'User-Agent': 'Mozilla/5.0'}

success = 0
failed = 0

for slug, url in image_urls.items():
    try:
        product = Product.objects.get(slug=slug)
        filename = f"products/{slug}.jpg"
        filepath = f"media/{filename}"
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as response:
            with open(filepath, 'wb') as f:
                f.write(response.read())
        product.image = filename
        product.save()
        print(f"✅ {product.name}")
        success += 1
    except Exception as e:
        print(f"❌ {slug}: {e}")
        failed += 1

print(f"\n🎉 Done! {success} images downloaded, {failed} failed.")
