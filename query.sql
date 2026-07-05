create database fastapitask;

use fastapitask;
create table if not exists services (
		id INT AUTO_INCREMENT PRIMARY KEY,
        service_id VARCHAR(255) UNIQUE NOT NULL,
        customer_name VARCHAR(255) NOT NULL,
        customer_contact VARCHAR(255) NOT NULL,
        vehicle_number VARCHAR(255) NOT NULL,
        vehicle_model VARCHAR(255) NOT NULL,
        service_type VARCHAR(255) NOT NULL,
        service_date DATE NOT NULL,
        service_cost DECIMAL(10,2) NOT NULL,
        mechanic_name VARCHAR(255) NOT NULL,
        service_status VARCHAR(255)  NOT NULL
);


INSERT INTO services
( 
 service_id,customer_name,customer_contact,vehicle_number, vehicle_model, service_type,service_date,service_cost, mechanic_name, service_status
)
VALUES(
    'V003','Rama','9603125954','TS36M8099','CAR','Oil Change','2026-07-03','25000.00','Rajesh','Pending'
);


select * from services;
desc services;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(500) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    role VARCHAR(100) NOT NULL DEFAULT 'user'
);

select * from  users;