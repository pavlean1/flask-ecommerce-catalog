import random
from faker import Faker
from base import Session, engine, Base
from models import Product, Category, Tag, Review

# Initialize Faker
fake = Faker()

def populate_database():
    session = Session()
    print("🚀 Starting data population...")

    # 1. Fetch ALL existing categories from the database
    cat_objects = session.query(Category).all()
    
    if not cat_objects:
        print("❌ Error: No categories found in the database!")
        print("   Please create at least one category via the Web UI first.")
        session.close()
        return

    print(f"   Found {len(cat_objects)} existing categories.")

    # 2. Ensure some Tags exist (or fetch existing ones)
    tag_names = ['Best Seller', 'New Arrival', 'Discount', 'Limited Edition', 'Eco-Friendly']
    tag_objects = []
    for name in tag_names:
        existing = session.query(Tag).filter_by(name=name).first()
        if not existing:
            tag = Tag(name=name)
            session.add(tag)
            tag_objects.append(tag)
        else:
            tag_objects.append(existing)
    
    session.commit()

            # Definitions for random generation
    adjectives = ['Small', 'Ergonomic', 'Rustic', 'Smart', 'Sleek', 'Fantastic', 'Incredible']
    materials = ['Steel', 'Wooden', 'Concrete', 'Plastic', 'Cotton', 'Granite', 'Rubber']
    products = ['Chair', 'Car', 'Computer', 'Keyboard', 'Mouse', 'Bike', 'Ball', 'Gloves', 'Pants', 'Shirt', 'Table', 'Shoes', 'Hat', 'Towels', 'Soap', 'Tuna', 'Chicken', 'Fish', 'Cheese', 'Bacon', 'Pizza', 'Salad', 'Sausages', 'Chips']

    # 3. Generate Dummy Products linked to REAL categories
    for i in range(20): 
        # FIX: Randomly construct a realistic product name
        title = f"{random.choice(adjectives)} {random.choice(materials)} {random.choice(products)}"
        
        price = round(random.uniform(10.0, 999.0), 2)
        
                
        # Pick a random EXISTING category
        category = random.choice(cat_objects)
        
        product = Product(title=title, price=price, category=category)


        # Pick a random EXISTING category
        category = random.choice(cat_objects)
        
        product = Product(title=title, price=price, category=category)

        
        # Randomly assign 0-2 tags
        product.tags = random.sample(tag_objects, k=random.randint(0, 2))
        
        session.add(product)
        session.commit() # Commit to get ID

        # 4. Add Random Reviews
        for _ in range(random.randint(0, 3)):
            review = Review(
                rating=random.randint(2, 5), # Skew towards better ratings
                comment=fake.sentence(),
                product=product
            )
            session.add(review)
            
        print(f"   + Added: {title} -> {category.name}")

    session.commit()
    session.close()
    print("\n✅ Database populated with data linked to your existing categories!")

if __name__ == '__main__':
    confirm = input("Add 20 fake products to existing categories? (y/n): ")
    if confirm.lower() == 'y':
        populate_database()
