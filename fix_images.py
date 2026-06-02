import os
import django
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from store.models import Product

os.makedirs('media/products', exist_ok=True)

# Fixed URLs for the 3 failed products
fix_urls = {
    'yoga-mat-premium': 'https://images.unsplash.com/photo-1575052814086-f385e2e2ad1b?w=400',
    'electric-toothbrush': 'https://images.unsplash.com/photo-1607613009820-a29f7bb81c04?w=400',
    'remote-control-car': 'https://images.unsplash.com/photo-1594736797933-d0501ba2fe65?w=400',
}

headers = {'User-Agent': 'Mozilla/5.0'}

for slug, url in fix_urls.items():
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
    except Exception as e:
        print(f"❌ {slug}: {e}")

print("\n🎉 Done!")
