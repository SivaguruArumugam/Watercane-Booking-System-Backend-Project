from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector
def sql_connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="user_register",
        port=3306
    )
app = FastAPI()

# ___________________________Welocme!__________________________________________
@app.get("/")
def welcome():
    return {"message":"Welcome"}

# ____________________________User Registration_________________________________

class UserRegister(BaseModel):
    user_id: str
    name: str
    email: str
    ph_no: int
    address: str
    password: str

@app.post("/user/register")
def register(item: UserRegister):
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"INSERT INTO datas (name, email,ph_no,address,password) VALUES ('{item.name}','{item.email}','{item.ph_no}','{item.address}','{item.password}')")
    mydb.commit()
    mydb.close()
    return {"name": item.name, "email": item.email, "ph_number": item.ph_no, "address": item.address, "password": item.password,}


# ___________________Admin Login________________________

class Items(BaseModel):
    username: str
    password: str

@app.post("/admin/login")
def admin_login(items: Items):
    if items.username == "admin" and items.password == "admin123":
        return {"message": "Login Successful"}
    return {"message": "Login Failed"}

# ____________________________User Login____________________________

class UserLogin(BaseModel):
    ph_no: int
    password: str

@app.post("/user/login")
def user_login(items: UserLogin):
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM datas WHERE ph_no='{items.ph_no}' AND password='{items.password}'")
    datas = cursor.fetchone()
    if datas:
        return {"message": "Login Successful"}
    return {"message": "Login Failed"}

#_____________________________add canes__________________________

class Items(BaseModel):
    cane_number: str
    capacity: int
    price: int
    status: str

@app.post("/admin/add-cane")
def admin_cane(items: Items):
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"INSERT INTO canes (cane_number,capacity,price,status) VALUES ('{items.cane_number}','{items.capacity}','{items.price}','{items.status}')")
    mydb.commit()
    mydb.close()
    return {"message": "Cane Added"}

@app.get("/admin/view-cane")
def admin_view_cane():
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM canes WHERE status='available'")
    data = cursor.fetchall()
    return {"Cane Data": data}

#___________________________view canes_______________________________

@app.get("/user/view_cane")
def view_cane():
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute("SELECT * FROM canes WHERE status='available'")
    data = cursor.fetchall()
    return{"Available Cane":data}

#_________________________user Booking_______________________________

class Items(BaseModel):
    name : str
    ph_no : int
    address : str
    booking_cane_number : str

@app.post("/user/booking")
def user_booking(items: Items):
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"insert into booking values ('{items.name}','{items.ph_no}','{items.address}','{items.booking_cane_number}')")
    mydb.commit()
    cursor.execute(f"SELECT * FROM canes WHERE cane_number='{items.booking_cane_number}'")
    cursor.fetchall()
    mydb.close()
    return{"message": "Booking Added"}


#_____________________________admin Approval__________________________

class Items(BaseModel):
    booking_cane_number : str

@app.post("/admin/booking-approve")
def admin_booking_approve(items: Items):
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM canes WHERE cane_number = '{items.booking_cane_number}' AND status = 'Available'")
    show = cursor.fetchall()
    cursor.close()
    mydb.close()
    if show:
        return {"message": "Booking Approved","show":show}
    else:
        return {"message": "Booking Not Approved"}

#________________________user View Booking_____________________________

@app.get("/user/view-bookings")
def user_view_bookings():
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"select * from booking")
    data = cursor.fetchall()
    cursor.close()
    return{"Bookings":data}

#_______________________view users_________________________________

@app.get("/admin/view-users")
def view_users():
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM datas")
    data = cursor.fetchall()
    return{"Users":data}

#_____________________________admin view Boookings_______________________

@app.get("/admin/view-bookings")
def admin_view_bookings():
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"select * from booking")
    data = cursor.fetchall()
    cursor.close()
    return{"Bookings":data}

#_____________________________User Edit Details______________________________

class UpdateDeatils(BaseModel):
    name: str
    email: str
    ph_no: int
    address: str
    password: str

@app.post("/user/login/edit-details")
def user_edit_details(items: UpdateDeatils):
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"update values into datas name='{items.name}', email='{items.email}', ph_no='{items.ph_no}', address='{items.address}', password='{items.password} where user_id='{items.user.id}' ')")
    mydb.commit()
    mydb.close()
    data = cursor.fetchall()
    return{"message": "Edited Successfully", "Edited Datas":data}

#__________________________Delete User Details___________________________

@app.delete("/user/delete-details")
def user_delete_details(items: UpdateDeatils):
    mydb = sql_connect()
    cursor = mydb.cursor(dictionary=True)
    cursor.execute(f"delete table datas where user_id='{items.user_id}'")
    mydb.commit()
    mydb.close()
    data = cursor.fetchall()
    return{"message": "Deleted Successfully", "Deleted Datas":data}