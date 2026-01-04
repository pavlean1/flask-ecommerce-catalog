from base import Session, engine, Base
from models import Category, Product, Tag, Review

Base.metadata.create_all(engine)
session = Session()

# 1 - Create Categories
electronics = Category(name="Electronics")
home_living = Category(name="Home & Living")
fitness = Category(name="Fitness")

# 2 - Create Tags
sale_tag = Tag(name="On Sale")
new_arrival = Tag(name="New Arrival")
premium = Tag(name="Premium")

# 3 - Create Products and Assign Tags
# Product 1 (Electronics - already exists in logic, but here for completeness)
laptop = Product(title="Gaming Laptop", price=1200.0, category=electronics)
laptop.tags = [sale_tag, premium]

# Product 2 (Home & Living)
lamp = Product(title="Smart LED Lamp", price=45.0, category=home_living)
lamp.tags = [new_arrival]

# Product 3 (Fitness)
dumbbells = Product(title="Adjustable Dumbbells", price=150.0, category=fitness)
dumbbells.tags = [sale_tag]

# Product 4 (Fitness)
yoga_mat = Product(title="Eco-Friendly Yoga Mat", price=30.0, category=fitness)
yoga_mat.tags = [new_arrival, premium]

# 4 - Create Reviews for Each Product
reviews = [
    Review(comment="Fastest laptop I've owned.", rating=5, product=laptop),
    Review(comment="Heavy but good.", rating=4, product=laptop),
    Review(comment="Love the color options!", rating=5, product=lamp),
    Review(comment="Connectivity is a bit spotty.", rating=3, product=lamp),
    Review(comment="Perfect for home workouts.", rating=5, product=dumbbells),
    Review(comment="One plate was slightly scratched.", rating=4, product=dumbbells),
    Review(comment="Very grippy, no slipping.", rating=5, product=yoga_mat),
    Review(comment="A bit thin for my knees.", rating=3, product=yoga_mat),
    Review(comment="High quality material.", rating=5, product=yoga_mat)
]

# 5 - Persist and Commit
session.add_all([electronics, home_living, fitness]) # Adding categories cascades to products
session.add_all(reviews)
session.commit()

# 6 - Final Query and Detailed Output
all_products = session.query(Product).all()
print("\n--- E-COMMERCE PRODUCT CATALOG ---")
for p in all_products:
    tag_names = ", ".join([t.name for t in p.tags])
    print(f"\nPRODUCT: {p.title} | CATEGORY: {p.category.name} | PRICE: ${p.price}")
    print(f"TAGS: [{tag_names}]")
    print("REVIEWS:")
    for r in p.reviews:
        print(f"  - [{r.rating}/5] {r.comment}")

session.close()
