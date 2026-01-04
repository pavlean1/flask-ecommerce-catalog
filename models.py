from sqlalchemy import Column, String, Integer, Float, ForeignKey, Table
from sqlalchemy.orm import relationship
from base import Base

# Many-to-Many association for Products and Tags
product_tag_association = Table(
    'product_tag', Base.metadata,
    Column('product_id', Integer, ForeignKey('products.id')),
    Column('tag_id', Integer, ForeignKey('tags.id', ondelete="CASCADE"))
)

class Category(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    products = relationship("Product", backref="category")

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    price = Column(Float)
    category_id = Column(Integer, ForeignKey('categories.id'))
    tags = relationship("Tag", secondary=product_tag_association)
    reviews = relationship("Review", backref="product", cascade="all, delete-orphan")

class Tag(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True)
    name = Column(String)

class Review(Base):
    __tablename__ = 'reviews'
    id = Column(Integer, primary_key=True)
    comment = Column(String)
    rating = Column(Integer)
    product_id = Column(Integer, ForeignKey('products.id'))
