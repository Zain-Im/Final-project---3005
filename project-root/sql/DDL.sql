DROP TABLE IF EXISTS EquipmentIssue CASCADE;
DROP TABLE IF EXISTS Equipment CASCADE;
DROP TABLE IF EXISTS TrainerAvailability CASCADE;
DROP TABLE IF EXISTS Trainer CASCADE;
DROP TABLE IF EXISTS Admin CASCADE;
DROP TABLE IF EXISTS HealthMetric CASCADE;
DROP TABLE IF EXISTS Payments CASCADE;
DROP TABLE IF EXISTS Bills CASCADE;
DROP TABLE IF EXISTS FitnessGoal CASCADE;
DROP TABLE IF EXISTS Member CASCADE;

-- Drop trigger and function if they exist
DROP TRIGGER IF EXISTS fitness_goal_trigger ON FitnessGoal CASCADE;
DROP FUNCTION IF EXISTS set_goal_number();
DROP VIEW IF EXISTS MemberLookupView;


CREATE TABLE Member (
member_id SERIAL PRIMARY KEY,
fname VARCHAR(50) NOT NULL,
lname VARCHAR(50) NOT NULL,
phone VARCHAR(20),
email VARCHAR(100) NOT NULL UNIQUE,
gender VARCHAR(20),
date_of_birth DATE
);


CREATE TABLE FitnessGoal (
member_id INTEGER NOT NULL REFERENCES Member(member_id),
goal_number INTEGER NOT NULL,
goal_type VARCHAR(50) NOT NULL,
target_value INTEGER NOT NULL,
PRIMARY KEY (member_id, goal_number)

);
--Required Trigger
--Purpose: Goal number must be unique for any given member_id, the trigger essentially
--makes goal number a serial integer that increments for any unique member id
CREATE OR REPLACE FUNCTION set_goal_number()
RETURNS TRIGGER
LANGUAGE plpgsql
AS
$$
DECLARE
    max_goal INT;
BEGIN
    -- Only assign goal_number if it is not provided
    IF NEW.goal_number IS NULL THEN
        -- Find the current maximum goal_number for this member
        SELECT COALESCE(MAX(goal_number), 0)
        INTO max_goal
        FROM FitnessGoal
        WHERE member_id = NEW.member_id;

        -- Set the new goal_number to one higher than the max
        NEW.goal_number := max_goal + 1;
    END IF;

    RETURN NEW;
END;
$$;

CREATE TRIGGER fitness_goal_trigger
BEFORE INSERT ON FitnessGoal
FOR EACH ROW
EXECUTE FUNCTION set_goal_number();

CREATE TABLE Bills (
bill_id SERIAL PRIMARY KEY,
total NUMERIC(10,2) NOT NULL,
member_id INTEGER NOT NULL REFERENCES Member(member_id)
);


CREATE TABLE Payments (
payment_id SERIAL PRIMARY KEY,
date DATE NOT NULL,
amount_paid NUMERIC(10,2) NOT NULL,
bill_id INTEGER NOT NULL REFERENCES Bills(bill_id)
);

--Required index
--Purpose: Payments is undeniably the biggest table in this theoratical database
--theres more members than trainers, each member can have many bills, each bill can have many payments
--Naturally when querying the payments table we will query for payments that match a specific bill_id
--Therefore naturally an index on bill_id would be very helpful
CREATE INDEX payments_bill_id_index
ON Payments(bill_id);

CREATE TABLE HealthMetric (
member_id INTEGER NOT NULL REFERENCES Member(member_id),
date DATE NOT NULL,
time TIME NOT NULL,
heart_rate INTEGER,
height NUMERIC(5,2),
weight NUMERIC(5,2),
PRIMARY KEY (member_id, date, time)
);


CREATE TABLE Admin (
admin_id SERIAL PRIMARY KEY,
fname VARCHAR(50) NOT NULL,
lname VARCHAR(50) NOT NULL,
phone VARCHAR(20),
email VARCHAR(100) NOT NULL UNIQUE
);


CREATE TABLE Trainer (
trainer_id SERIAL PRIMARY KEY,
fname VARCHAR(50) NOT NULL,
lname VARCHAR(50) NOT NULL,
phone VARCHAR(20),
email VARCHAR(100) NOT NULL UNIQUE
);


CREATE TABLE TrainerAvailability (
availability_id SERIAL PRIMARY KEY,
start_time TIME NOT NULL,
end_time TIME NOT NULL,
date DATE NOT NULL,
trainer_id INTEGER NOT NULL REFERENCES Trainer(trainer_id)
);


CREATE TABLE Equipment (
equipment_id SERIAL PRIMARY KEY,
name VARCHAR(100) NOT NULL
);


CREATE TABLE EquipmentIssue (
issue_id SERIAL PRIMARY KEY,
description TEXT NOT NULL,
operational_status VARCHAR(20) NOT NULL, --operational, not-operational
date DATE NOT NULL,
time TIME NOT NULL,
equipment_id INTEGER NOT NULL REFERENCES Equipment(equipment_id)
);

--Required view
CREATE OR REPLACE VIEW MemberLookupView AS
SELECT
    m.member_id,
    m.fname,
    m.lname,
    
    -- Latest health metric per member
    hm.date AS last_metric_date,
    hm.time AS last_metric_time,
    hm.heart_rate,
    hm.height,
    hm.weight,

    -- Fitness goals
    fg.goal_number,
    fg.goal_type,
    fg.target_value

FROM Member m

-- Join latest health metric per member
LEFT JOIN LATERAL (
    SELECT *
    FROM HealthMetric hm2
    WHERE hm2.member_id = m.member_id
    ORDER BY date DESC, time DESC
    LIMIT 1
) hm ON TRUE

-- Join all fitness goals
LEFT JOIN LATERAL (
    SELECT *
    FROM FitnessGoal fg2
    WHERE fg2.member_id = m.member_id
    ORDER BY goal_number DESC
    LIMIT 1
) fg ON TRUE;