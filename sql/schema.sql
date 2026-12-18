CREATE DATABASE IF NOT EXISTS smart_complaint_router;

USE smart_complaint_router;


CREATE TABLE IF NOT EXISTS departments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(100) NOT NULL,
    contact VARCHAR(100)
);


CREATE TABLE IF NOT EXISTS complaints (
    id INT AUTO_INCREMENT PRIMARY KEY,
    description TEXT NOT NULL,
    location VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    priority VARCHAR(50),
    department_id INT,
    status VARCHAR(50) DEFAULT 'Submitted',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (department_id)
        REFERENCES departments(id)
);


INSERT INTO departments (name, category, contact)
SELECT 'Road Maintenance Department', 'Road', 'road@example.com'
WHERE NOT EXISTS (
    SELECT 1 FROM departments WHERE category = 'Road'
);


INSERT INTO departments (name, category, contact)
SELECT 'Water Supply Department', 'Water', 'water@example.com'
WHERE NOT EXISTS (
    SELECT 1 FROM departments WHERE category = 'Water'
);


INSERT INTO departments (name, category, contact)
SELECT 'Electrical Department', 'Electricity', 'electric@example.com'
WHERE NOT EXISTS (
    SELECT 1 FROM departments WHERE category = 'Electricity'
);


INSERT INTO departments (name, category, contact)
SELECT 'Waste Management Department', 'Waste', 'waste@example.com'
WHERE NOT EXISTS (
    SELECT 1 FROM departments WHERE category = 'Waste'
);