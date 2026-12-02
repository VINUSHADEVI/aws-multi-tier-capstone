Multi-Tier Web Application on AWS

1. Project Overview

This project is a student portal built as an AWS capstone project. It allows users to view student information stored in a database through a web application.

The goal is to deploy a web application on AWS with separate application and database layers, controlled network access, secure handling of database credentials, and monitoring.

2. Features and User Workflow

The application provides the following features:

* A Student Portal home page
* A student directory retrieved from the database
* A health-check endpoint
* An Application Load Balancer to route incoming requests
* EC2 instances to run the Flask application
* An Auto Scaling Group connected to the load balancer
* Amazon RDS to store student information
* AWS Secrets Manager to retrieve database credentials
* CloudWatch monitoring, alarms, and application logs
* SNS email notifications for configured alarms

User Workflow

1. A user opens the application through the Application Load Balancer.
2. The load balancer forwards the request to a healthy application instance.
3. The Flask application processes the request.
4. For student information, the application connects to Amazon RDS and retrieves the records.
5. The application returns the result to the user.

3. Architecture and Request Flow

The application is deployed in the AWS Mumbai Region (ap-south-1).

The architecture separates the application and database layers. The Application Load Balancer receives application requests and forwards them to EC2 application instances. The Flask application connects to Amazon RDS to retrieve student information.

The application retrieves database credentials from AWS Secrets Manager and uses TLS when connecting to the database.

CloudWatch is used to monitor selected AWS metrics and collect application logs. CloudWatch alarms can send notifications through Amazon SNS.

The architecture diagram will be included at:

infrastructure/architecture-diagram.png

4. AWS Services Used

AWS Service	Purpose
Amazon VPC	Provides the network environment for the application
Amazon EC2	Runs the Flask web application
Application Load Balancer	Receives requests and forwards them to healthy application instances
EC2 Auto Scaling	Manages the configured application instance capacity
Amazon RDS	Stores student information
AWS Secrets Manager	Stores and supplies database credentials
Amazon CloudWatch	Provides metrics, dashboards, alarms, and application logs
Amazon SNS	Sends email notifications for configured alarms
Amazon S3	Stores project-related AWS artifacts

5. Application Endpoints

Endpoint	Purpose
/	Displays the Student Portal
/health	Returns the application health status
/students	Returns student directory information

6. Prerequisites

The following are required to deploy or maintain the application:

* An AWS account with access to the required services
* The project’s VPC, subnets, route tables, and security groups
* An EC2 instance with Python and the required application packages
* An Amazon RDS database containing the application database and student records
* A database secret stored in AWS Secrets Manager
* An EC2 IAM role with the required permissions to access the secret
* The database TLS certificate available on the EC2 instance
* The application code and requirements.txt file

The AWS resources and configuration must be set up before the application can run.

7. Deployment Instructions

The application is hosted on EC2 and managed by a systemd service.

The deployment process is:

1. Create or use the required VPC, subnets, and security groups.
2. Configure the Amazon RDS database and prepare the application database.
3. Store the database credentials in AWS Secrets Manager.
4. Attach an appropriate IAM role to the EC2 application instance.
5. Place the application code and required TLS certificate on the EC2 instance.
6. Install the Python packages listed in requirements.txt.
7. Configure the application to use the correct database endpoint, database name, and secret.
8. Start or restart the application’s systemd service.
9. Verify the application through the Application Load Balancer and check the health endpoint.

The exact resource configuration depends on the AWS environment. Do not place real passwords or secret values in this repository.

8. Configuration

The application requires database connection information and access to the database secret.

Database credentials are retrieved from AWS Secrets Manager. The application also requires the database endpoint, database name, and TLS certificate path to match the deployment environment.

The .env.example file contains example configuration only. Its values are placeholders and must be replaced with the correct configuration when needed.

Do not commit real passwords, secret values, access keys, private keys, or other credentials to GitHub.

9. Security Decisions

The project uses the following security measures:

* The application and database are placed in separate network layers.
* Security groups restrict communication between the load balancer, application instances, and database.
* Database credentials are stored in AWS Secrets Manager rather than directly in the application code.
* The EC2 application uses an IAM role to access required AWS services.
* The application connects to the database using TLS.
* Application logs are delivered to CloudWatch Logs.
* The GitHub repository does not contain real credentials or private keys.

10. Monitoring and Logging

Amazon CloudWatch is used to monitor the application infrastructure.

The project includes a dashboard with metrics for:

* EC2 CPU utilization
* Application Load Balancer request count
* RDS database connections
* RDS CPU utilization

The configured CloudWatch alarms include:

* High EC2 CPU utilization
* High RDS database connections
* Application Load Balancer 5xx errors

Amazon SNS is configured to send email notifications for the alarms.

Application logs are delivered to the CloudWatch log group:

/capstone/application

11. Cost Estimate

The project uses the AWS Mumbai Region (ap-south-1).

The monthly cost estimate will account for the project’s actual resource configuration and expected usage, including EC2, the load balancer, RDS, VPC endpoints, CloudWatch, Secrets Manager, SNS, and S3 where applicable.

The cost estimate and its assumptions will be documented in:

docs/cost-estimate.md

Estimated costs may differ from actual AWS charges depending on usage, data transfer, storage, and how long resources remain running. Actual charges should be checked in AWS Billing and Cost Management.

12. Testing and Validation

The following have been verified during the project:

* The application opens through the Application Load Balancer.
* The application health endpoint responds.
* The student directory is connected to the database.
* Application logs appear in CloudWatch Logs.
* The CloudWatch dashboard and configured alarms are in place.
* The SNS email subscription is confirmed.
* The Auto Scaling Group is attached to the load balancer target group.
* Healthy targets have been observed in the target group.

A controlled scaling test was not performed. CloudFront deployment is not included in the completed project.

Screenshots and other project evidence will be stored in:

docs/screenshots/

13. Known Limitations

* A controlled Auto Scaling demonstration was not performed.
* CloudFront deployment was not completed.
* The cost estimate is being finalized and will be updated with the selected resource configuration and usage assumptions.
* The application depends on the AWS resources and configuration described in this document.

14. Application URL
    
http://capstone-web-alb-1135642774.ap-south-1.elb.amazonaws.com  

16. Project Author

Vinushadevi Vairavan

This project was completed individually as part of the AWS Cloud Computing Internship Program.
