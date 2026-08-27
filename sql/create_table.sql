CREATE DATABASE IF NOT EXISTS health_db;
USE health_db;

CREATE TABLE IF NOT EXISTS diabetes_metrics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    y_target INT NOT NULL COMMENT 'Perkembangan penyakit setelah 1 tahun',
    age INT NOT NULL COMMENT 'Usia dalam tahun',
    ldl DECIMAL(6, 2) NOT NULL COMMENT 'Low-density lipoproteins',
    hdl INT NOT NULL COMMENT 'High-density lipoproteins',
    tch DECIMAL(6, 2) NOT NULL COMMENT 'Total cholesterol / HDL',
    ltg DECIMAL(8, 4) NOT NULL COMMENT 'Triglycerides',
    glu INT NOT NULL COMMENT 'Blood sugar',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);