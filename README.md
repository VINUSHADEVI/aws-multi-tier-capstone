# AWS Multi-Tier Web Application

## Project Overview
This project demonstrates the development and deployment of a multi-tier web application using Amazon Web Services (AWS).

The application is designed to display student information stored in a MySQL database through a simple web interface.

## AWS Services Used
- **Amazon VPC:** Provides the network environment.
- **Amazon EC2:** Hosts the Flask web application.
- **Amazon RDS (MySQL):** Stores student information.
- **Application Load Balancer (ALB):** Distributes incoming application traffic to the EC2 instance.
- **Amazon S3:** Stores application-related files.
- **AWS IAM:** Manages permissions and access to AWS resources.

## Technologies Used
- Python
- Flask
- MySQL
- PyMySQL
- HTML and CSS
- Git and GitHub

## Application Features
- Displays a homepage with the total number of students.
- Retrieves student records from the MySQL database.
- Displays student details, including name, course, email, and department.
- Provides a health-check endpoint to verify application availability.

## Architecture
The application follows a multi-tier architecture:

**User → Application Load Balancer → EC2 (Flask Application) → Amazon RDS (MySQL)**

## Security
- Database access is restricted through security groups.
- Database credentials are supplied using environment variables.
- EC2 uses an IAM role for AWS resource access.

## Project Outcome
Successfully deployed a Flask-based student management application on AWS and integrated it with an Amazon RDS MySQL database.
