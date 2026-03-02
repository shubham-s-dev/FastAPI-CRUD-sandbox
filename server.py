from fastapi import FastAPI , HTTPException , Depends
from pydantic import BaseModel
import sqlite3


class Product(BaseModel):
    id : str
    name : str
    price : float
    units_sold : int

app = FastAPI()

def get_db():
    con = sqlite3.connect('store.db')
    
    try:
        yield con 
    finally:
        con.close()

@app.post("/api/revenue")
def create_product(product : Product, con = Depends(get_db)):
    
    try:
        cursor = con.cursor()
        insert_query = '''INSERT INTO Reports (id, name, price, units_sold) VALUES (?, ?, ?, ?)'''
        cursor.execute(insert_query, (product.id, product.name, product.price, product.units_sold))
        con.commit()

        total_price = product.price * product.units_sold
        return {
        "name": product.name,
        "price": product.price,
        "units" : product.units_sold,
        "total_revenue": total_price,
        "message": f"Created product: {product.name}"
        }
    
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Product ID already exists")
    
    except sqlite3.Error as e :
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


@app.get("/")
def home_page():
    return {"message": "Welcome to the Financial API. Go to /api/revenue to see the database."}

@app.get("/api/revenue")
def get_all_products(con = Depends(get_db)):
    
    try:
        cursor = con.cursor()
        select_query = '''SELECT * FROM Reports'''
        cursor.execute(select_query)
        rows = cursor.fetchall()

        reports = {}
        for row in rows :
            name = row[1]
            price = row[2]
            units = row[3]

            total = price * units
            reports[name] = f"{units} units sold. total: {total}"

        return reports
    
    except sqlite3.Error as e :
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
   
    

@app.get("/api/revenue/{product_name}")
def get_single_product(product_name: str, con = Depends(get_db)):

    if len(product_name) < 3:
        raise HTTPException(status_code=400, detail="Search term must be at least 3 characters long.")
    
    try:
            cursor = con.cursor()
            select_query = '''SELECT * FROM Reports WHERE name LIKE ? LIMIT 5'''
            cursor.execute(select_query, (f"{product_name}%",))
            rows = cursor.fetchall()
            
            if not rows :
                raise HTTPException(status_code=404, detail="Product ID not found")
            else:
                search_results = {}

                for row in rows :
                    name = row[1]
                    price = row[2]
                    units = row[3]

                    total = price * units 
                    search_results[name] = f"{units} units sold. total: {total}"

            return search_results
        
    except sqlite3.Error as e :
            raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


@app.delete("/api/revenue/{product_id}")
def delete_product(product_id: str, con = Depends(get_db)):

    try:
        cursor = con.cursor()
        delete_query = '''DELETE FROM Reports WHERE id = ?'''
        cursor.execute(delete_query, (product_id,))
        if cursor.rowcount == 0 :
            raise HTTPException(status_code=404, detail="Product ID not found")
        else:
            con.commit()
            return {"message": f"Product {product_id} has been deleted."}

    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

    
@app.put("/api/revenue/{product_id}")
def update_product(product_id: str, product : Product, con = Depends(get_db)):

    try:
        cursor = con.cursor()
        update_query = '''UPDATE Reports SET name = ?, price = ?, units_sold = ? WHERE id = ?'''
        cursor.execute(update_query,(product.name, product.price, product.units_sold, product_id))
        if cursor.rowcount == 0 :
            raise HTTPException(status_code=404, detail="Product ID not found")
        else:
            con.commit()
            return{"message": "Product updated successfully", "new_data": product}
        
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    
