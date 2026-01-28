create database school_admin_db;
use school_admin_db;

crecreate table students(
student_name varchar(50),
dob varchar(50),
gender varchar(10),
class varchar(25),
section varchar(25),
mobile_number
);


CREATE TABLE IF NOT EXISTS fees (
    fee_id INT AUTO_INCREMENT PRIMARY KEY,
    amount INT NOT NULL,
    paid_date DATE NOT NULL,
    status ENUM('Paid', 'Unpaid') NOT NULL
);


create table Drawing_team(
student_id int auto_increment primary key,
student_name varchar(255),
gender varchar(25),
age int,
phone_number varchar(15)
);


create table Music_team(
student_id int auto_increment primary key,
student_name varchar(255),
gender varchar(25),
age int,
phone_number varchar(15)
);

create table Yoga_team(
student_id int auto_increment primary key,
student_name varchar(255),
gender varchar(25),
age int,
phone_number varchar(15)
);

create table sports_team(
student_id int auto_increment primary key,
student_name varchar(255),
gender varchar(25),
age int,
phone_number varchar(15)
);



















select * from students;
select * from hostel;
select * from library;
select * from fees;








create table users (
    id int primary key auto_increment,
    username varchar(50),
    password varchar(50)
);

insert into users (username, password) values ('arlo', '12345');

select * from users;







