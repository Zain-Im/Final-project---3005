INSERT INTO Member (fname, lname, phone, email, gender, date_of_birth) VALUES
('Zain', 'Imran', '(905) 555-1234', 'zain@example.com', 'Male', '1995-06-15'),
('Aisha', 'Khan', '(905) 555-5678', 'aisha@example.com', 'Female', '1998-03-22'),
('Omar', 'Ali', '(905) 555-9012', 'omar@example.com', 'Male', '1990-11-05'),
('Sara', 'Yusuf', '(905) 555-3456', 'sara@example.com', 'Female', '2000-01-17');

INSERT INTO FitnessGoal (member_id, goal_type, target_value) VALUES
(1, 'Weight(lbs)', 165),
(1, 'Running Distance(km)', 5),
(2, 'Body fat(%)', 20);

INSERT INTO Bills (total, member_id) VALUES
(100.00, 1),
(200.00, 2),
(150.50, 3),
(300.00, 4);


INSERT INTO Payments (date, amount_paid, bill_id) VALUES
('2025-11-01', 100.00, 1),
('2025-11-03', 50.00, 2),
('2025-11-05', 100.00, 2),
('2025-11-06', 300.00, 4);

INSERT INTO HealthMetric (member_id, date, time, heart_rate, height, weight) VALUES
(1, '2025-11-01', '08:00:00', 72, 175.50, 70.00),
(2, '2025-11-02', '09:30:00', 68, 160.00, 60.50),
(3, '2025-11-03', '07:45:00', 80, 180.00, 75.00),
(4, '2025-11-04', '10:00:00', 75, 165.00, 62.00);

INSERT INTO Admin (fname, lname, phone, email) VALUES
('John', 'Doe', '(905) 555-1111', 'john.doe@example.com'),
('Jane', 'Smith', '(905) 555-2222', 'jane.smith@example.com'),
('Mike', 'Brown', '(905) 555-3333', 'mike.brown@example.com');

INSERT INTO Trainer (fname, lname, phone, email) VALUES
('Ali', 'Hassan', '(905) 555-4444', 'ali.hassan@example.com'),
('Fatima', 'Rashid', '(905) 555-5555', 'fatima.rashid@example.com'),
('Hassan', 'Khalid', '(905) 555-6666', 'hassan.khalid@example.com');

INSERT INTO TrainerAvailability (start_time, end_time, date, trainer_id) VALUES
('08:00:00', '12:00:00', '2025-12-01', 1),
('13:00:00', '17:00:00', '2025-12-01', 1),
('09:00:00', '12:00:00', '2025-12-02', 2),
('14:00:00', '18:00:00', '2025-12-02', 3);

INSERT INTO Equipment (name) VALUES
('Treadmill'),
('Dumbbells Set'),
('Exercise Bike'),
('Yoga Mat');

INSERT INTO EquipmentIssue (description, operational_status, date, time, equipment_id) VALUES
('Belt slipping', 'Not-Operational', '2025-11-10', '10:30:00', 1),
('Loose handle', 'Operational', '2025-11-11', '11:00:00', 2),
('Screen malfunction', 'Not-Operational', '2025-11-12', '09:15:00', 3);