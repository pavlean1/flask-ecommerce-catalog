# coding=utf-8
from base import Session
from models import Product, Category, Review, Tag

session = Session()

print("\n" + "="*40)
print("FULL CATALOG MASTER LIST")
print("="*40)

# Query all categories and their related products
categories = session.query(Category).all()

for cat in categories:
    print(f"\nCATEGORY: {cat.name.upper()}")
    print("-" * 20)
    
    if not cat.products:
        print("  (No products in this category)")
    
    for p in cat.products:
        # Get tags for the product
        tag_list = ", ".join([t.name for t in p.tags]) if p.tags else "None"
        
        print(f"PRODUCT: {p.title}")
        print(f"  > Price: ${p.price}")
        print(f"  > Tags:  {tag_list}")
        
        # Get reviews for the product
        if p.reviews:
            print("  > Reviews:")
            for r in p.reviews:
                print(f"    - [{r.rating}/5] {r.comment}")
        else:
            print("  > Reviews: No reviews yet")

print("\n" + "="*40)
session.close()
