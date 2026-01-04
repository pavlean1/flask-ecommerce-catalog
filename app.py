from flask import Flask, render_template, request, redirect, url_for
from sqlalchemy.orm import joinedload
from base import Session
from models import Product, Category, Tag, Review
from sqlalchemy import text 
from sqlalchemy import func
import csv
import io
from flask import Response 

# ... (Keep existing code) ...

app = Flask(__name__)


@app.route('/')
def index():
    session = Session()
    categories = session.query(Category).all()
    tags = session.query(Tag).all()
    
    # --- STATISTICS QUERIES ---
    stats = {
        'total_products': session.query(func.count(Product.id)).scalar() or 0,
        'total_value': session.query(func.sum(Product.price)).scalar() or 0.0,
        'avg_price': session.query(func.avg(Product.price)).scalar() or 0.0,
        'total_reviews': session.query(func.count(Review.id)).scalar() or 0
    }
    
    # Check for search query (Optional improvement for later)
    search_query = request.args.get('q')
    query = session.query(Product).options(
        joinedload(Product.category),
        joinedload(Product.tags),
        joinedload(Product.reviews)
    )
    
    if search_query:
        query = query.filter(Product.title.ilike(f'%{search_query}%'))
        
    products = query.all()
    
    session.close()
    # Pass 'stats' dictionary to the template
    return render_template('index.html', categories=categories, products=products, tags=tags, stats=stats)


@app.route('/delete_product/<int:product_id>', methods=['POST'])
def delete_product(product_id):
    session = Session()
    try:
        # Fetch the product by ID
        product = session.query(Product).get(product_id)
        
        if product:
            session.delete(product)
            session.commit()
            print(f"Deleted product {product_id}")
        else:
            print("Product not found")
            
    except Exception as e:
        print(f"Error deleting product: {e}")
        session.rollback()
    finally:
        session.close()
    
    return redirect(url_for('index'))



@app.route('/sql_runner', methods=['GET', 'POST'])
def sql_runner():
    session = Session()
    result = None
    error = None
    query = ""
    
    if request.method == 'POST':
        query = request.form['query']
        action = request.form.get('action', 'execute') # Check which button was clicked

        try:
            result_proxy = session.execute(text(query))
            
            if result_proxy.returns_rows:
                # Fetch all data immediately
                columns = result_proxy.keys()
                rows = result_proxy.fetchall()
                
                # IF DOWNLOAD CLICKED: Generate CSV
                if action == 'download':
                    # Create an in-memory string buffer
                    si = io.StringIO()
                    cw = csv.writer(si)
                    
                    # Write headers and rows
                    cw.writerow(columns)
                    cw.writerows(rows)
                    
                    # Return as a file download
                    output = si.getvalue()
                    return Response(
                        output,
                        mimetype="text/csv",
                        headers={"Content-Disposition": "attachment;filename=query_results.csv"}
                    )

                # IF EXECUTE CLICKED: Show normally
                result = {
                    "columns": columns,
                    "rows": rows
                }
            else:
                session.commit()
                result = {"message": "Query executed successfully (No rows returned)."}
                
        except Exception as e:
            error = str(e)
            session.rollback()
        finally:
            session.close()
            
    return render_template('sql_runner.html', result=result, error=error, query=query)


# ... (Keep existing add_product and add_category routes same as before) ...
@app.route('/add_product', methods=['POST'])
def add_product():
    session = Session()
    try:
        title = request.form['title']
        price = float(request.form['price'])
        category_id = int(request.form['category_id'])
        category = session.query(Category).get(category_id)
        if category:
            new_product = Product(title=title, price=price, category=category)
            session.add(new_product)
            session.commit()
    except Exception as e:
        print(f"Error: {e}")
        session.rollback()
    finally:
        session.close()
    return redirect(url_for('index'))

@app.route('/add_category', methods=['POST'])
def add_category():
    session = Session()
    try:
        name = request.form['category_name']
        if name:
            session.add(Category(name=name))
            session.commit()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        session.close()
    return redirect(url_for('index'))

# --- NEW ROUTES ---

@app.route('/add_tag', methods=['POST'])
def add_tag():
    session = Session()
    try:
        name = request.form['tag_name']
        if name:
            session.add(Tag(name=name))
            session.commit()
    except Exception as e:
        print(f"Error adding tag: {e}")
    finally:
        session.close()
    return redirect(url_for('index'))

@app.route('/assign_tag', methods=['POST'])
def assign_tag():
    session = Session()
    try:
        product_id = int(request.form['product_id'])
        tag_id = int(request.form['tag_id'])
        
        product = session.query(Product).get(product_id)
        tag = session.query(Tag).get(tag_id)
        
        if product and tag:
            # Check if tag is already assigned to avoid duplicates
            if tag not in product.tags:
                product.tags.append(tag)
                session.commit()
    except Exception as e:
        print(f"Error assigning tag: {e}")
    finally:
        session.close()
    return redirect(url_for('index'))

@app.route('/add_review', methods=['POST'])
def add_review():
    session = Session()
    try:
        product_id = int(request.form['product_id'])
        rating = int(request.form['rating'])
        comment = request.form['comment']
        
        product = session.query(Product).get(product_id)
        
        if product:
            new_review = Review(rating=rating, comment=comment, product=product)
            session.add(new_review)
            session.commit()
    except Exception as e:
        print(f"Error adding review: {e}")
    finally:
        session.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
