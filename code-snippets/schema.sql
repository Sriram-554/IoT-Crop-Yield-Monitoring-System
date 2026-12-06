-- IoT Crop Yield Monitoring System
-- Proposed MySQL Schema (aligned with ER diagram in the project report)

CREATE DATABASE IF NOT EXISTS crop_yield_db;
USE crop_yield_db;

-- Farmers / Users
CREATE TABLE FARMER (
    farmer_id      INT AUTO_INCREMENT PRIMARY KEY,
    name           VARCHAR(100) NOT NULL,
    phone          VARCHAR(20),
    email          VARCHAR(120) UNIQUE NOT NULL,
    password_hash  VARCHAR(255) NOT NULL,
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Farms
CREATE TABLE FARM (
    farm_id     INT AUTO_INCREMENT PRIMARY KEY,
    farmer_id   INT NOT NULL,
    farm_name   VARCHAR(100) NOT NULL,
    location    VARCHAR(200),
    area_ha     DECIMAL(8,2),
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farmer_id) REFERENCES FARMER(farmer_id) ON DELETE CASCADE
);

-- Sensor Devices
CREATE TABLE SENSOR_DEVICE (
    device_id   VARCHAR(50) PRIMARY KEY,
    farm_id     INT NOT NULL,
    device_name VARCHAR(100),
    status      ENUM('active','inactive','maintenance') DEFAULT 'active',
    api_key_hash VARCHAR(255),
    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farm_id) REFERENCES FARM(farm_id) ON DELETE CASCADE
);

-- Sensor Readings
CREATE TABLE SENSOR_READING (
    reading_id     BIGINT AUTO_INCREMENT PRIMARY KEY,
    device_id      VARCHAR(50) NOT NULL,
    timestamp      DATETIME NOT NULL,
    soil_moisture  DECIMAL(5,2),
    temperature    DECIMAL(5,2),
    humidity       DECIMAL(5,2),
    light          DECIMAL(8,2),
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (device_id) REFERENCES SENSOR_DEVICE(device_id) ON DELETE CASCADE,
    INDEX idx_device_time (device_id, timestamp)
);

-- Crop Seasons
CREATE TABLE CROP_SEASON (
    season_id        INT AUTO_INCREMENT PRIMARY KEY,
    farm_id          INT NOT NULL,
    crop_type        VARCHAR(50) NOT NULL,
    variety          VARCHAR(80),
    sowing_date      DATE,
    cultivated_area  DECIMAL(8,2),
    status           ENUM('active','completed','cancelled') DEFAULT 'active',
    created_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farm_id) REFERENCES FARM(farm_id) ON DELETE CASCADE
);

-- Yield Predictions
CREATE TABLE YIELD_PREDICTION (
    prediction_id   INT AUTO_INCREMENT PRIMARY KEY,
    season_id       INT NOT NULL,
    predicted_yield DECIMAL(8,3),
    unit            VARCHAR(20) DEFAULT 't/ha',
    model_version   VARCHAR(30),
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (season_id) REFERENCES CROP_SEASON(season_id) ON DELETE CASCADE
);

-- Alerts
CREATE TABLE ALERT (
    alert_id    INT AUTO_INCREMENT PRIMARY KEY,
    device_id   VARCHAR(50) NOT NULL,
    parameter   VARCHAR(50),
    threshold   DECIMAL(8,2),
    actual_value DECIMAL(8,2),
    message     VARCHAR(255),
    status      ENUM('open','acknowledged','resolved') DEFAULT 'open',
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (device_id) REFERENCES SENSOR_DEVICE(device_id) ON DELETE CASCADE
);

-- Administrators
CREATE TABLE ADMIN (
    admin_id      INT AUTO_INCREMENT PRIMARY KEY,
    name          VARCHAR(100) NOT NULL,
    email         VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
