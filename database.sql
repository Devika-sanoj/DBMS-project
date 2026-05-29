CREATE DATABASE mood_manager;

USE mood_manager;

CREATE TABLE moods (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mood_name VARCHAR(50),
    task_suggestion VARCHAR(255)
);

INSERT INTO moods (mood_name, task_suggestion) VALUES
('Happy 😊', 'Go for exercise'),
('Sad 😢', 'Listen to music'),
('Anxious 😰', 'Practice deep breathing'),
('Tired 😴', 'Take some rest'),
('Motivated 💖', 'Complete your assignment');