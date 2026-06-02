import os
import django
import sys
import urllib.request
import random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from store.models import Category, Product

# Clear existing
Product.objects.all().delete()
Category.objects.all().delete()
print("🗑️  Cleared existing products and categories...")

os.makedirs('media/products', exist_ok=True)

headers = {'User-Agent': 'Mozilla/5.0'}

# 10 Categories
categories_data = [
    {'name': 'Electronics',      'slug': 'electronics'},
    {'name': 'Clothing',         'slug': 'clothing'},
    {'name': 'Home & Kitchen',   'slug': 'home-kitchen'},
    {'name': 'Sports & Fitness', 'slug': 'sports-fitness'},
    {'name': 'Books',            'slug': 'books'},
    {'name': 'Beauty & Health',  'slug': 'beauty-health'},
    {'name': 'Toys & Games',     'slug': 'toys-games'},
    {'name': 'Furniture',        'slug': 'furniture'},
    {'name': 'Food & Grocery',   'slug': 'food-grocery'},
    {'name': 'Automotive',       'slug': 'automotive'},
]

cats = {}
for c in categories_data:
    obj = Category.objects.create(name=c['name'], slug=c['slug'])
    cats[c['name']] = obj
print(f"✅ {len(cats)} categories created!\n")

# One image per category (reused for all products in that category)
category_images = {
    'Electronics':      'https://images.unsplash.com/photo-1518770660439-4636190af475?w=400',
    'Clothing':         'https://images.unsplash.com/photo-1467043237213-65f2da53396f?w=400',
    'Home & Kitchen':   'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=400',
    'Sports & Fitness': 'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=400',
    'Books':            'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=400',
    'Beauty & Health':  'https://images.unsplash.com/photo-1571781926291-c477ebfd024b?w=400',
    'Toys & Games':     'https://images.unsplash.com/photo-1587654780291-39c9404d746b?w=400',
    'Furniture':        'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=400',
    'Food & Grocery':   'https://images.unsplash.com/photo-1542838132-92c53300491e?w=400',
    'Automotive':       'https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?w=400',
}

# Download one image per category
cat_image_files = {}
print("📥 Downloading category images...")
for cat_name, url in category_images.items():
    try:
        slug = cats[cat_name].slug
        filename = f"products/cat_{slug}.jpg"
        filepath = f"media/{filename}"
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            with open(filepath, 'wb') as f:
                f.write(resp.read())
        cat_image_files[cat_name] = filename
        print(f"  ✅ {cat_name}")
    except Exception as e:
        cat_image_files[cat_name] = ''
        print(f"  ❌ {cat_name}: {e}")

# Product templates per category
product_templates = {
    'Electronics': [
        ('Smartphone', ['Pro', 'Ultra', 'Max', 'Plus', 'Lite', 'Mini', 'Edge', 'Neo', 'Air', 'X']),
        ('Laptop', ['Pro', 'Air', 'Ultra', 'Gaming', 'Business', 'Student', 'Slim', 'Plus', 'Max', 'X']),
        ('Wireless Headphones', ['Pro', 'Ultra', 'Max', 'Plus', 'Lite', 'Mini', 'Sport', 'Studio', 'Elite', 'Air']),
        ('Smart Watch', ['Series 1', 'Series 2', 'Series 3', 'Pro', 'Ultra', 'Sport', 'Classic', 'Fit', 'Active', 'Max']),
        ('Tablet', ['Pro', 'Air', 'Mini', 'Ultra', 'Plus', 'Lite', 'Max', 'Neo', 'X', 'Elite']),
        ('Bluetooth Speaker', ['Mini', 'Max', 'Pro', 'Portable', 'Outdoor', 'Party', 'Studio', 'Home', 'Bass', 'Ultra']),
        ('Smart TV', ['32 inch', '43 inch', '50 inch', '55 inch', '65 inch', '75 inch', '4K', 'OLED', 'QLED', 'Full HD']),
        ('Gaming Console', ['Pro', 'Lite', 'Mini', 'Ultra', 'Plus', 'Neo', 'Elite', 'Max', 'Classic', 'X']),
        ('Camera', ['DSLR', 'Mirrorless', 'Action', 'Vlog', '4K', 'Pro', 'Ultra', 'Mini', 'Sport', 'Travel']),
        ('Power Bank', ['10000mAh', '20000mAh', '30000mAh', 'Mini', 'Pro', 'Fast Charge', 'Slim', 'Solar', 'Wireless', 'Ultra']),
    ],
    'Clothing': [
        ("Men's T-Shirt", ['White', 'Black', 'Blue', 'Red', 'Green', 'Grey', 'Navy', 'Yellow', 'Orange', 'Purple']),
        ("Women's Dress", ['Floral', 'Casual', 'Formal', 'Summer', 'Evening', 'Maxi', 'Mini', 'Wrap', 'Shift', 'A-Line']),
        ("Men's Jeans", ['Slim', 'Regular', 'Skinny', 'Straight', 'Relaxed', 'Bootcut', 'Tapered', 'Jogger', 'Cargo', 'Classic']),
        ("Women's Top", ['Casual', 'Formal', 'Crop', 'Tank', 'Off-Shoulder', 'Ruffle', 'Tie-Dye', 'Striped', 'Plain', 'Printed']),
        ("Sneakers", ['White', 'Black', 'Blue', 'Red', 'Grey', 'Multi', 'Neon', 'Classic', 'Sport', 'Casual']),
        ("Hoodie", ['Black', 'Grey', 'Navy', 'White', 'Red', 'Green', 'Blue', 'Yellow', 'Pink', 'Purple']),
        ("Jacket", ['Denim', 'Leather', 'Bomber', 'Puffer', 'Windbreaker', 'Trench', 'Varsity', 'Fleece', 'Rain', 'Blazer']),
        ("Women's Jeans", ['Skinny', 'Boyfriend', 'Mom', 'Flare', 'Straight', 'High-Waist', 'Ripped', 'Cropped', 'Wide-Leg', 'Jegging']),
        ("Men's Shorts", ['Cargo', 'Chino', 'Athletic', 'Swim', 'Denim', 'Jogger', 'Classic', 'Board', 'Training', 'Casual']),
        ("Socks Pack", ['White 6-Pack', 'Black 6-Pack', 'Ankle 6-Pack', 'Sports 3-Pack', 'Colorful 5-Pack', 'Wool 3-Pack', 'No-Show 6-Pack', 'Crew 6-Pack', 'Compression 3-Pack', 'Kids 6-Pack']),
    ],
    'Home & Kitchen': [
        ('Coffee Maker', ['Basic', 'Pro', 'Drip', 'Espresso', 'French Press', 'Cold Brew', 'Pour Over', 'Automatic', 'Programmable', 'Travel']),
        ('Blender', ['Personal', 'Professional', '1000W', '1500W', 'Portable', 'Immersion', 'High Speed', 'Ninja', 'Bullet', 'Smart']),
        ('Air Fryer', ['2L', '3.5L', '5L', '6L', 'XL', 'Digital', 'Analog', 'Pro', 'Smart', 'Dual']),
        ('Cookware Set', ['3-Piece', '5-Piece', '8-Piece', '10-Piece', '12-Piece', 'Ceramic', 'Cast Iron', 'Stainless', 'Non-Stick', 'Copper']),
        ('Bedding Set', ['Single', 'Double', 'Queen', 'King', 'White', 'Grey', 'Blue', 'Pink', 'Floral', 'Striped']),
        ('Vacuum Cleaner', ['Robot', 'Cordless', 'Upright', 'Handheld', 'Canister', 'Wet & Dry', 'HEPA', 'Bagless', 'Compact', 'Industrial']),
        ('Lamp', ['Desk', 'Floor', 'Table', 'Bedside', 'LED', 'Smart', 'Vintage', 'Modern', 'Reading', 'Night']),
        ('Storage Organizer', ['Wardrobe', 'Kitchen', 'Bathroom', 'Drawer', 'Shelf', 'Under Bed', 'Pantry', 'Closet', 'Garage', 'Office']),
        ('Wall Clock', ['Modern', 'Vintage', 'Digital', 'Analog', 'Silent', 'Large', 'Small', 'Wooden', 'Metal', 'Decorative']),
        ('Dish Rack', ['2-Tier', 'Foldable', 'Stainless', 'Over Sink', 'Corner', 'Large', 'Compact', 'Bamboo', 'Plastic', 'Chrome']),
    ],
    'Sports & Fitness': [
        ('Yoga Mat', ['Basic', 'Premium', 'Thick', 'Travel', 'Anti-Slip', 'Eco', 'Extra Long', 'Printed', 'Cork', 'TPE']),
        ('Dumbbell', ['2kg', '4kg', '6kg', '8kg', '10kg', '12kg', '15kg', '20kg', 'Adjustable', 'Rubber']),
        ('Running Shoes', ['Men Size 8', 'Men Size 9', 'Men Size 10', 'Men Size 11', 'Women Size 6', 'Women Size 7', 'Women Size 8', 'Kids Size 4', 'Kids Size 5', 'Unisex']),
        ('Water Bottle', ['500ml', '750ml', '1L', 'Insulated', 'Stainless', 'BPA Free', 'Collapsible', 'With Filter', 'Sports', 'Smart']),
        ('Jump Rope', ['Basic', 'Speed', 'Weighted', 'Adjustable', 'LED', 'Beaded', 'Cable', 'Cloth', 'Pro', 'Kids']),
        ('Fitness Tracker', ['Basic', 'Pro', 'Heart Rate', 'GPS', 'Slim', 'Sport', 'Waterproof', 'Sleep Tracker', 'Kids', 'Ultra']),
        ('Cycling Gloves', ['Half Finger', 'Full Finger', 'Padded', 'Waterproof', 'Anti-Slip', 'Breathable', 'MTB', 'Road', 'Racing', 'Winter']),
        ('Foam Roller', ['Short', 'Long', 'Textured', 'Smooth', 'Vibrating', 'Extra Firm', 'Soft', 'Travel', 'Half Round', 'Grid']),
        ('Protein Shaker', ['500ml', '700ml', '1L', 'Electric', 'Stainless', 'BPA Free', 'With Storage', 'Leak Proof', 'Smart', 'Blender Ball']),
        ('Sports Bag', ['Small', 'Medium', 'Large', 'Gym', 'Duffle', 'Backpack', 'Waterproof', 'With Shoes Compartment', 'Rolling', 'Foldable']),
    ],
    'Books': [
        ('Self Help Book', ['Vol 1', 'Vol 2', 'Edition 1', 'Edition 2', 'Revised', 'Updated', 'New', 'Classic', 'Bestseller', 'Special']),
        ('Business Book', ['Starter', 'Advanced', 'Pro', 'Strategy', 'Marketing', 'Finance', 'Leadership', 'Startup', 'Growth', 'Success']),
        ('Novel', ['Mystery', 'Thriller', 'Romance', 'Fantasy', 'Sci-Fi', 'Horror', 'Drama', 'Adventure', 'Historical', 'Comedy']),
        ('Programming Book', ['Python', 'JavaScript', 'Java', 'C++', 'Django', 'React', 'Machine Learning', 'Data Science', 'Web Dev', 'AI']),
        ('Children Book', ['Age 3-5', 'Age 6-8', 'Age 9-12', 'Picture Book', 'Story Book', 'Activity Book', 'Coloring Book', 'Educational', 'Adventure', 'Fairy Tale']),
        ('Cooking Book', ['Beginner', 'Advanced', 'Vegan', 'Baking', 'Desserts', 'Asian', 'Italian', 'BBQ', 'Healthy', 'Quick Meals']),
        ('History Book', ['Ancient', 'Medieval', 'Modern', 'World War', 'Roman Empire', 'Egyptian', 'Asian', 'American', 'European', 'African']),
        ('Science Book', ['Physics', 'Chemistry', 'Biology', 'Astronomy', 'Mathematics', 'Geology', 'Ecology', 'Genetics', 'Neuroscience', 'Quantum']),
        ('Travel Guide', ['Europe', 'Asia', 'America', 'Africa', 'Australia', 'Middle East', 'Southeast Asia', 'South America', 'Caribbean', 'Mediterranean']),
        ('Art Book', ['Drawing', 'Painting', 'Watercolor', 'Sketching', 'Digital Art', 'Photography', 'Calligraphy', 'Sculpture', 'Illustration', 'Design']),
    ],
    'Beauty & Health': [
        ('Face Cream', ['Day', 'Night', 'Anti-Aging', 'Moisturizing', 'Brightening', 'SPF 30', 'SPF 50', 'Organic', 'Sensitive', 'Hydrating']),
        ('Shampoo', ['Dry Hair', 'Oily Hair', 'Normal', 'Color Safe', 'Anti-Dandruff', 'Volumizing', 'Smoothing', 'Organic', 'Kids', 'Men']),
        ('Perfume', ['Floral', 'Woody', 'Fresh', 'Oriental', 'Citrus', 'Aquatic', 'Spicy', 'Sweet', 'Musk', 'Unisex']),
        ('Lipstick', ['Red', 'Pink', 'Nude', 'Berry', 'Coral', 'Plum', 'Matte', 'Glossy', 'Long-Lasting', 'Moisturizing']),
        ('Vitamin Supplement', ['Vitamin C', 'Vitamin D', 'Vitamin B12', 'Omega 3', 'Zinc', 'Iron', 'Calcium', 'Magnesium', 'Collagen', 'Biotin']),
        ('Face Mask', ['Clay', 'Sheet', 'Peel Off', 'Hydrating', 'Brightening', 'Anti-Acne', 'Charcoal', 'Gold', 'Collagen', 'Vitamin C']),
        ('Body Lotion', ['Whitening', 'Moisturizing', 'Anti-Aging', 'SPF', 'Vitamin E', 'Shea Butter', 'Aloe Vera', 'Cocoa Butter', 'Lavender', 'Rose']),
        ('Eye Shadow Palette', ['Neutral', 'Smoky', 'Colorful', 'Glitter', 'Matte', 'Shimmer', 'Pastel', 'Earth Tones', 'Warm', 'Cool']),
        ('Hair Oil', ['Argan', 'Coconut', 'Castor', 'Olive', 'Almond', 'Jojoba', 'Rosemary', 'Vitamin E', 'Keratin', 'Moroccan']),
        ('Nail Polish', ['Red', 'Pink', 'Nude', 'Blue', 'Black', 'White', 'Glitter', 'French', 'Gel', 'Matte']),
    ],
    'Toys & Games': [
        ('Action Figure', ['Spider-Man', 'Batman', 'Iron Man', 'Captain America', 'Thor', 'Hulk', 'Wonder Woman', 'Superman', 'Flash', 'Aquaman']),
        ('Board Game', ['Classic', 'Strategy', 'Family', 'Party', 'Educational', 'Trivia', 'Word', 'Card', 'Adventure', 'Cooperative']),
        ('Remote Control Toy', ['Car', 'Helicopter', 'Drone', 'Boat', 'Monster Truck', 'Robot', 'Airplane', 'Tank', 'Buggy', 'Motorcycle']),
        ('Puzzle', ['100 Pieces', '250 Pieces', '500 Pieces', '1000 Pieces', '1500 Pieces', '2000 Pieces', '3D', 'Wooden', 'Magnetic', 'Kids']),
        ('Building Blocks', ['50 Pieces', '100 Pieces', '200 Pieces', '500 Pieces', 'Creative', 'City', 'Space', 'Castle', 'Farm', 'Vehicle']),
        ('Doll', ['Baby', 'Fashion', 'Princess', 'Barbie Style', 'Soft', 'Interactive', 'Newborn', 'Toddler', 'Collectible', 'Dress Up']),
        ('Educational Toy', ['Math', 'Science', 'Language', 'Art', 'Music', 'STEM', 'Coding', 'Geography', 'Memory', 'Sorting']),
        ('Outdoor Toy', ['Bicycle', 'Scooter', 'Kite', 'Frisbee', 'Ball Set', 'Jump Rope', 'Badminton', 'Water Gun', 'Sandbox', 'Swing']),
        ('Card Game', ['UNO', 'Snap', 'Memory', 'Go Fish', 'War', 'Crazy Eights', 'Old Maid', 'Slapjack', 'Spoons', 'Rummy']),
        ('Stuffed Animal', ['Teddy Bear', 'Bunny', 'Cat', 'Dog', 'Elephant', 'Lion', 'Monkey', 'Unicorn', 'Dinosaur', 'Panda']),
    ],
    'Furniture': [
        ('Chair', ['Office', 'Gaming', 'Dining', 'Rocking', 'Accent', 'Folding', 'Lounge', 'Bar', 'Bean Bag', 'Ergonomic']),
        ('Desk', ['Study', 'Office', 'Gaming', 'Standing', 'Corner', 'Foldable', 'L-Shaped', 'Small', 'Large', 'Adjustable']),
        ('Bookshelf', ['3-Tier', '4-Tier', '5-Tier', 'Corner', 'Floating', 'Ladder', 'Cube', 'Industrial', 'Wooden', 'Metal']),
        ('Sofa', ['2-Seater', '3-Seater', 'L-Shape', 'Recliner', 'Sectional', 'Loveseat', 'Sleeper', 'Futon', 'Ottoman', 'Chesterfield']),
        ('Wardrobe', ['2-Door', '3-Door', '4-Door', 'Sliding', 'Corner', 'Mirror', 'With Drawers', 'Walk-In', 'Kids', 'Portable']),
        ('Bed Frame', ['Single', 'Double', 'Queen', 'King', 'Platform', 'Storage', 'Bunk', 'Loft', 'Canopy', 'Adjustable']),
        ('Coffee Table', ['Round', 'Square', 'Rectangular', 'Glass', 'Wooden', 'Metal', 'Marble', 'With Storage', 'Lift Top', 'Nesting']),
        ('Dining Table', ['2-Seater', '4-Seater', '6-Seater', '8-Seater', 'Round', 'Rectangular', 'Extendable', 'Glass', 'Wooden', 'Marble']),
        ('Nightstand', ['1-Drawer', '2-Drawer', 'With Shelf', 'Floating', 'Small', 'Large', 'Wooden', 'Metal', 'Modern', 'Classic']),
        ('TV Stand', ['40 inch', '50 inch', '60 inch', '70 inch', 'With Storage', 'Floating', 'Corner', 'Industrial', 'Modern', 'Rustic']),
    ],
    'Food & Grocery': [
        ('Green Tea', ['Regular', 'Matcha', 'Jasmine', 'Mint', 'Honey', 'Lemon', 'Ginger', 'Chamomile', 'Organic', 'Premium']),
        ('Coffee Beans', ['Arabica', 'Robusta', 'Espresso', 'Dark Roast', 'Medium Roast', 'Light Roast', 'Organic', 'Decaf', 'Flavored', 'Single Origin']),
        ('Nuts Mix', ['Almonds', 'Cashews', 'Walnuts', 'Pistachios', 'Macadamia', 'Hazelnuts', 'Peanuts', 'Mixed', 'Roasted', 'Raw']),
        ('Honey', ['Raw', 'Manuka', 'Clover', 'Acacia', 'Wildflower', 'Organic', 'Dark', 'Light', 'Creamed', 'Infused']),
        ('Olive Oil', ['Extra Virgin', 'Pure', 'Light', 'Organic', 'Flavored', 'Spanish', 'Italian', 'Greek', 'Cold Pressed', 'Premium']),
        ('Protein Bar', ['Chocolate', 'Vanilla', 'Peanut Butter', 'Berry', 'Caramel', 'Cookies & Cream', 'Mint', 'Coconut', 'Almond', 'Cinnamon']),
        ('Pasta', ['Spaghetti', 'Penne', 'Fusilli', 'Rigatoni', 'Tagliatelle', 'Farfalle', 'Linguine', 'Lasagne', 'Organic', 'Gluten Free']),
        ('Chocolate', ['Dark 70%', 'Dark 85%', 'Milk', 'White', 'Hazelnut', 'Almond', 'Mint', 'Orange', 'Sea Salt', 'Sugar Free']),
        ('Granola', ['Original', 'Honey', 'Chocolate', 'Berry', 'Coconut', 'Almond', 'Cinnamon', 'Low Sugar', 'Organic', 'Protein']),
        ('Spice Set', ['Italian', 'Indian', 'Mexican', 'BBQ', 'Asian', 'Mediterranean', 'Herb', 'Chili', 'Curry', 'Organic']),
    ],
    'Automotive': [
        ('Car Seat Cover', ['Black', 'Grey', 'Beige', 'Red', 'Blue', 'Leather', 'Fabric', 'Universal', 'Custom Fit', 'Cooling']),
        ('Car Charger', ['Single Port', 'Dual Port', 'Triple Port', 'Fast Charge', 'USB-C', 'Wireless', 'Solar', 'LED', 'Smart', 'Heavy Duty']),
        ('Dash Cam', ['1080P', '4K', 'Night Vision', 'Wide Angle', 'Front & Rear', 'GPS', 'WiFi', 'Parking Mode', 'Compact', 'Pro']),
        ('Car Air Freshener', ['Vanilla', 'Lavender', 'Ocean', 'Pine', 'Citrus', 'Rose', 'Oud', 'Mint', 'Coffee', 'New Car']),
        ('Steering Wheel Cover', ['Black', 'Leather', 'Suede', 'Carbon Fiber', 'Pink', 'Blue', 'Universal', 'Anti-Slip', 'Heated', 'Sports']),
        ('Car Vacuum', ['Handheld', 'Cordless', 'Wet & Dry', 'Mini', 'Portable', 'High Power', 'USB', 'With Filter', 'Compact', 'Professional']),
        ('Tire Inflator', ['Digital', 'Portable', 'Fast Inflate', '12V', 'Cordless', 'Heavy Duty', 'Compact', 'Auto Shut Off', 'LED', 'Smart']),
        ('Car Phone Holder', ['Dashboard', 'Windshield', 'Air Vent', 'Cup Holder', 'Magnetic', 'Universal', 'Adjustable', 'Wireless Charging', 'Heavy Duty', 'Foldable']),
        ('Jump Starter', ['1000A', '2000A', 'Portable', 'With Air Compressor', 'LED', 'Compact', 'Heavy Duty', 'Smart', 'Solar', 'Multi-Function']),
        ('Floor Mats', ['Rubber', 'Carpet', 'All Weather', '3-Piece', '4-Piece', 'Custom Fit', 'Universal', 'Waterproof', 'Luxury', 'Sport']),
    ],
}

descriptions = {
    'Electronics': 'High-quality electronic device with advanced features and modern design. Perfect for everyday use.',
    'Clothing': 'Comfortable and stylish clothing made from premium quality fabric. Great fit for all occasions.',
    'Home & Kitchen': 'Durable and functional home product designed to make your life easier and more comfortable.',
    'Sports & Fitness': 'Premium sports equipment to help you achieve your fitness goals faster and more effectively.',
    'Books': 'Engaging and informative book packed with valuable knowledge and insights. A must-read.',
    'Beauty & Health': 'Premium beauty and health product formulated with high-quality ingredients for best results.',
    'Toys & Games': 'Fun and entertaining toy/game suitable for all ages. Safe, durable, and high quality.',
    'Furniture': 'Elegant and sturdy furniture piece crafted from high-quality materials for long-lasting use.',
    'Food & Grocery': 'Fresh and natural food product packed with nutrients and delicious flavor. Healthy choice.',
    'Automotive': 'High-performance automotive accessory designed to enhance your driving experience.',
}

print("\n📦 Adding 1000 products...")
count = 0
for cat_name, templates in product_templates.items():
    category = cats[cat_name]
    image_file = cat_image_files.get(cat_name, '')
    for product_name, variants in templates:
        for variant in variants:
            price = round(random.uniform(9.99, 999.99), 2)
            original = round(price * random.uniform(1.1, 1.5), 2)
            stock = random.randint(5, 100)
            slug = f"{product_name.lower().replace(' ', '-').replace('\"', '').replace(\"'\", '').replace('/', '-').replace('&', 'and')}-{variant.lower().replace(' ', '-').replace('\"', '').replace(\"'\", '').replace('/', '-').replace('&', 'and')}"
            slug = ''.join(c for c in slug if c.isalnum() or c == '-')[:80]
            # Make slug unique
            base_slug = slug
            i = 1
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{i}"
                i += 1
            Product.objects.create(
                name=f"{product_name} {variant}",
                slug=slug,
                category=category,
                price=price,
                original_price=original,
                stock=stock,
                description=descriptions[cat_name],
                available=True,
                image=image_file
            )
            count += 1
            if count % 100 == 0:
                print(f"  ✅ {count} products added...")

print(f"\n🎉 Done! {count} products added in {len(cats)} categories!")
