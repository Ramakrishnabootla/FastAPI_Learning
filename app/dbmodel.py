from sqlalchemy import Column,Integer,String, Date
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Servicesc(Base):
    __tablename__ = "services"
    id= Column(Integer,primary_key=True, index=True)
    service_id= Column(String)
    customer_name= Column(String)
    customer_contact= Column(String)
    vehicle_number= Column(String)
    vehicle_model= Column(String)
    service_type= Column(String)
    service_date= Column(Date)
    service_cost= Column(String)
    mechanic_name= Column(String)
    service_status= Column(String)
    
    