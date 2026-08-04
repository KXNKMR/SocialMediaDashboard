-- Run this whole file in MySQL (Workbench / CLI) to set up the database

CREATE DATABASE IF NOT EXISTS social_dashboard;
USE social_dashboard;

CREATE TABLE accounts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    platform VARCHAR(50) NOT NULL,
    followers_count INT NOT NULL,
    recorded_date DATE NOT NULL
);

CREATE TABLE posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    platform VARCHAR(50) NOT NULL,
    caption VARCHAR(255),
    likes INT DEFAULT 0,
    comments INT DEFAULT 0,
    shares INT DEFAULT 0,
    post_date DATE NOT NULL
);

-- Sample data so the dashboard shows something right away
INSERT INTO accounts (platform, followers_count, recorded_date) VALUES
('Instagram', 1200, '2026-07-01'),
('Instagram', 1350, '2026-07-15'),
('Instagram', 1500, '2026-08-01'),
('YouTube', 300, '2026-07-01'),
('YouTube', 450, '2026-08-01');

INSERT INTO posts (platform, caption, likes, comments, shares, post_date) VALUES
('Instagram', 'New reel drop!', 150, 20, 10, '2026-07-05'),
('Instagram', 'Behind the scenes', 90, 12, 5, '2026-07-20'),
('YouTube', 'Full tutorial video', 200, 35, 15, '2026-07-25');
