<<<<<<< HEAD
from fastapi import FastAPI, Depends, HTTPException,status
from sqlalchemy.orm import Session
from db import session
from schema import Services,ServicePatch, UserCreate,UserLogin,UserResponse
=======
from fastapi import FastAPI, Depends, HTTPException  
from sqlalchemy.orm import Session
from db import session
from schema import Services,ServicePatch
>>>>>>> 4cf1913d9d2e95db3f334166bb01ab4ce42d4ec6
from dbmodel import Servicesc

app = FastAPI()


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def initial_endpoiny():
    return {"message" : "Veichle Service Management System"}


@app.get("/api/services")
def get_all_services(
    veichle_model:str = None,
    service_status:str = None,
    mechanic_name:str = None,
    service_id:str = None,
<<<<<<< HEAD
    vehicle_number:str = None,
    customer_name:str = None,
=======
>>>>>>> 4cf1913d9d2e95db3f334166bb01ab4ce42d4ec6
    db:Session = Depends(get_db)
    
    ):
    # db_services = db.query(Servicesc).all()
    query_para= db.query(Servicesc)
    if query_para:
        if service_status:
            query_para = query_para.filter(Servicesc.service_status == service_status)
    
        if veichle_model:
            query_para = query_para.filter(Servicesc.vehicle_model == veichle_model)
            
        if mechanic_name:
            query_para = query_para.filter(Servicesc.mechanic_name == mechanic_name)
        if service_id:
            query_para = query_para.filter(Servicesc.service_id == service_id)
            
<<<<<<< HEAD
        if customer_name:
            query_para = query_para.filter(Servicesc.customer_name == customer_name)
            
        if vehicle_number:
            query_para = query_para.filter(Servicesc.vehicle_number == vehicle_number)
            
=======
>>>>>>> 4cf1913d9d2e95db3f334166bb01ab4ce42d4ec6
        return query_para.all()
    raise HTTPException(status_code=404,detail="no services found")


@app.get("/api/services/{id}")
def get_by_id(id:int,db: Session = Depends(get_db)):
    db_services = db.query(Servicesc).filter(Servicesc.id == id).first()
    if db_services:
        return db_services
    raise HTTPException(status_code=404,detail="no services found with that id")

@app.post("/api/services")
def post_service(serv: Services,db: Session = Depends(get_db)):
    db_serv_id = db.query(Servicesc).filter(Servicesc.service_id == serv.service_id).first() 
    db_id = db.query(Servicesc).filter(Servicesc.id == serv.id).first()
    if db_serv_id or db_id:
        raise HTTPException(status_code=409,detail="Service_id & id should be unique")
    else:
        # db_post = db.add(Servicesc(**serv.model_dump()))
        db_post = Servicesc(**serv.model_dump())
        db.add(db_post)
        db.commit()
        db.refresh(db_post)     
        return db_post 


@app.delete("/api/services/{id}")
def delete_service(id:int, db: Session = Depends(get_db)):
    db_del = db.query(Servicesc).filter(Servicesc.id == id).first()
    if db_del:
        db.delete(db_del)
        db.commit()
        return "deleted service"
    raise HTTPException(status_code=404,detail="no services found")

@app.put("/api/services/{id}")
def update_data(id:int,serv : Services, db: Session = Depends(get_db)):
    
    db_update = db.query(Servicesc).filter(Servicesc.id == id).first()
    if db_update:
        db_update.service_id = serv.service_id
        db_update.customer_name = serv.customer_name
        db_update.customer_contact = serv.customer_contact
        db_update.vehicle_number = serv.vehicle_number
        db_update.vehicle_model = serv.vehicle_model
        db_update.service_type = serv.service_type
        db_update.service_date = serv.service_date
        db_update.service_cost = serv.service_cost
        db_update.mechanic_name = serv.mechanic_name
        db_update.service_status = serv.service_status
        db.commit()
        return {"message" : "Updated Services"}    
    raise HTTPException(status_code=404,detail="no services found")



@app.patch("/api/services/{id}")
def update_specific_patch(id:int,serv : ServicePatch,db: Session = Depends(get_db) ):
    db_data= db.query(Servicesc).filter(Servicesc.id == id).first()
    if db_data:
        if serv.customer_name is not None:
            db_data.customer_name = serv.customer_name
        if serv.customer_contact is not None:
            db_data.customer_contact = serv.customer_contact
        if serv.service_id is not None:
            db_data.service_id = serv.service_id
        if serv.vehicle_number is not None:
            db_data.vehicle_number = serv.vehicle_number
        if serv.vehicle_model is not None:
            db_data.vehicle_model = serv.vehicle_model
        if serv.service_type is not None:
            db_data.service_type = serv.service_type
        if serv.service_date is not None:
            db_data.service_date = serv.service_date
        if serv.service_cost is not None:
            db_data.service_cost = serv.service_cost
        if serv.mechanic_name is not None:
            db_data.mechanic_name = serv.mechanic_name
        if serv.service_status is not None:
            db_data.service_status = serv.service_status
        db.commit()
        return "updated "
    
    raise HTTPException(status_code=404, detail="no id found")




@app.put("/api/servicess/{id}")
def updatef(id:int,upd : ServicePatch,db: Session = Depends(get_db)):
    db_update = db.query(Servicesc).filter(Servicesc.id == id).first()
    if not db_update:
        raise HTTPException(status_code=404, detail="no id found")
    up = upd.model_dump(exclude_unset = True)
    for key,value in up.items():
        setattr(db_update,key,value)
    db.commit()
    db.refresh(db_update)
<<<<<<< HEAD
    return db_update





#Authentication



@app.post("register", response_model=UserResponse,status_code=status.HTTP_201_CREATED)
def register(user:UserCreate, db: Session = Depends(get_db)):
    user_query= db.query(UserCreate).filter(UserCreate.email == user.email).first()
    
    
    
    return 0
=======
    return db_update
>>>>>>> 4cf1913d9d2e95db3f334166bb01ab4ce42d4ec6
