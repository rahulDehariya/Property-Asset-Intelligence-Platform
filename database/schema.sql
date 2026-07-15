CREATE TABLE room_status(
    room_status_id SERIAL PRIMARY KEY,
    status_code VARCHAR(100) NOT NULL,
    status_desc VARCHAR(255) NOT NULL,
    active BOOLEAN
);

CREATE TABLE tenancy_status(
    tenancy_status_id SERIAL PRIMARY KEY,
    status_code VARCHAR(100) NOT NULL,
    status_desc VARCHAR(255) NOT NULL,
    active BOOLEAN
);

CREATE TABLE maintenance_status(
    maintenance_status_id SERIAL PRIMARY KEY,
    status_code VARCHAR(100) NOT NULL,
    status_desc VARCHAR(255) NOT NULL,
    active BOOLEAN
);

CREATE TABLE contract_status(
    contract_status_id SERIAL PRIMARY KEY,
    status_code VARCHAR(100) NOT NULL,
    status_desc VARCHAR(255) NOT NULL,
    active BOOLEAN
);

--  user
 CREATE TABLE user_account (
    user_account_id SERIAL PRIMARY KEY,
    username VARCHAR(100),
    contractor BOOLEAN,
    cleaner BOOLEAN,
    manager BOOLEAN,
    inspector BOOLEAN,
    job_operative BOOLEAN,
    active BOOLEAN
);

--  Contract
CREATE TABLE contract (
    contract_id SERIAL PRIMARY KEY,
    supplier_name VARCHAR(100) NOT NULL,
    contract_type VARCHAR(100),
    start_date DATE,
    end_date DATE,
    contract_value DECIMAL(12,2),
    contract_status_id INT REFERENCES contract_status(contract_status_id)
);

-- sites

CREATE table site (
    site_id SERIAL PRIMARY KEY,
    site_name VARCHAR(100) NOT NULL,
    site_desc VARCHAR(255) NOT NULL,
    site_type VARCHAR(255) NOT NULL,
    description VARCHAR(255),
    zone VARCHAR(50),
    city VARCHAR(50)
);

-- building
CREATE TABLE building (
    building_id SERIAL PRIMARY KEY,
    site_id INT REFERENCES site(site_id) NOT NULL,
    building_code VARCHAR(100) NOT NULL,
    building_desc VARCHAR(255),
    asset_number VARCHAR(100),
    property_type VARCHAR(50),
    construction_year INT,
    floors INT,
    total_area FLOAT,
    last_renovation  DATE
);

-- Room

CREATE TABLE room (
    room_id SERIAL PRIMARY KEY,
    building_id INT REFERENCES building(building_id) NOT NULL,
    room_code VARCHAR(50),
    room_desc VARCHAR(100),
    room_type VARCHAR(50),
    area FLOAT,
    room_status_id INT REFERENCES room_status(room_status_id)
);

-- inspections
CREATE TABLE inspection (
    inspection_id SERIAL PRIMARY KEY,
    inspection_code VARCHAR(100) NOT NULL,
    site_id INT REFERENCES site(site_id) NOT NULL,
    building_id INT REFERENCES building(building_id),
    inspection_date DATE,
    user_account_id INT REFERENCES user_account(user_account_id),
    condition_score INT,
    issues_found INT
);

-- maintenance_job
CREATE TABLE maintenance_job (
    job_id SERIAL PRIMARY KEY,
    job_code VARCHAR(100) NOT NULL,
    site_id INT REFERENCES site(site_id) NOT NULL,
    building_id INT REFERENCES building(building_id),
    job_type VARCHAR(100),
    priority VARCHAR(20),
    emergency BOOLEAN,
    cost DECIMAL(10,2),
    completion_days INT,
    job_date DATE,
    contract_id INT REFERENCES contract(contract_id),
    maintenance_status_id INT REFERENCES maintenance_status(maintenance_status_id)
);

-- tenancies
CREATE TABLE tenancy (
    tenancy_id SERIAL PRIMARY KEY,
    tenancy_code VARCHAR(100) NOT NULL,
    room_id INT REFERENCES room(room_id),
    tenant_start DATE,
    tenant_end DATE,
    monthly_rent DECIMAL(10,2),
    tenancy_status_id INT REFERENCES tenancy_status(tenancy_status_id)
);

-- payment
CREATE TABLE payment (
    payment_id SERIAL PRIMARY KEY,
    payment_code VARCHAR(100) NOT NULL,
    tenancy_id INT REFERENCES tenancy(tenancy_id),
    payment_date DATE,
    amount DECIMAL(10,2),
    late_payment BOOLEAN
);

-- complaint
CREATE TABLE complaint (
    complaint_id SERIAL PRIMARY KEY,
    complaint_code VARCHAR(100) NOT NULL,
    room_id INT REFERENCES room(room_id),
    category VARCHAR(100),
    complaint_date DATE,
    resolved BOOLEAN
);



CREATE TABLE cleaning_schedule(
    cleaning_id SERIAL PRIMARY KEY,
    room_id INT REFERENCES room(room_id),
    cleaning_date DATE,
    frequency INT,
    completed BOOLEAN,
    user_account_id INT REFERENCES user_account(user_account_id)
);

CREATE TABLE incident (
 incident_id SERIAL PRIMARY KEY,
 incident_code VARCHAR(100) NOT NULL,
 incident_desc VARCHAR(255) NOT NULL,
 incident_type VARCHAR(100),
 building_id INT REFERENCES building(building_id),
 resolved BOOLEAN,
 user_account_id INT REFERENCES user_account(user_account_id)
);

