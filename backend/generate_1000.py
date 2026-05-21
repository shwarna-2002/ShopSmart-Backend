import pandas as pd
import random

categories = ['Electronics','Sports','Home','Health','Books','Fashion','Beauty','Toys','Grocery','Automotive']
base_names = {
    'Electronics': ['Headphones','Bluetooth Speaker','Smart Watch','Power Bank','Wireless Mouse','4K Monitor','Gaming Keyboard'],
    'Sports': ['Running Shoes','Yoga Mat','Water Bottle','Dumbbells','Fitness Tracker','Treadmill','Resistance Bands'],
    'Home': ['Desk Lamp','Coffee Maker','Air Fryer','Vacuum Cleaner','Bedsheet Set','Memory Foam Pillow','Wall Clock'],
    'Health': ['Protein Powder','Multivitamin','Digital Scale','Massage Gun','BP Monitor','Thermometer','First Aid Kit'],
    'Books': ['Self-Help Book','Science Fiction Novel','Cookbook','Biography','Manga','Mystery Thriller','Kids Storybook'],
    'Fashion': ['Cotton T-Shirt','Denim Jeans','Analog Watch','Leather Wallet','Sunglasses','Hoodie','Sneakers'],
    'Beauty': ['Face Cream','Hair Serum','Perfume','Lipstick','Face Wash','Sunscreen','Hair Dryer'],
    'Toys': ['Jigsaw Puzzle','Building Blocks','RC Car','Board Game','Action Figure','Doll House','Rubiks Cube'],
    'Grocery': ['Basmati Rice 5kg','Olive Oil 1L','Green Tea','Instant Coffee','Mixed Nuts','Oats','Honey'],
    'Automotive': ['Car Cover','Bike Helmet','Phone Holder','Car Vacuum','Seat Cover','Tyre Inflator','Dash Cam']
}
prefixes = ['Pro','Ultra','Smart','Eco','Premium','Lite','Max','Neo','Prime','Elite']

rows = []
for i in range(1, 1001):
    cat = random.choice(categories)
    name = f"{random.choice(prefixes)} {random.choice(base_names[cat])}"
    rows.append([i, name, cat, random.randint(99, 49999), round(random.uniform(3.0, 5.0), 1)])

df = pd.DataFrame(rows, columns=['id','name','category','price','rating'])
df.to_csv('data/products.csv', index=False)
print(f"Done! Created data/products.csv with {len(df)} rows")