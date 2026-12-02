# Multi-Tier Web Application on AWS

## Project Overview

This project demonstrates a multi-tier web application hosted on AWS. The application uses a Flask-based web server to display student information stored in an Amazon RDS database.

The infrastructure is designed to separate the web application and database layers, manage database credentials securely, and provide monitoring and logging.

## Features

- Flask web application
- Student directory backed by Amazon RDS
- Application health-check endpoint
- Application Load Balancer for incoming HTTP requests
- EC2 Auto Scaling Group attached to the load balancer
- Database credentials retrieved from AWS Secrets Manager
- Encrypted database connections using TLS
- CloudWatch dashboard, alarms, and application logs
- SNS email notifications for configured alarms

## Architecture

**Request flow:**

1. A user accesses the application through the Application Load Balancer.
2. The load balancer forwards the request to a healthy EC2 application instance.
3. The Flask application retrieves student information from Amazon RDS.
4. Database credentials are retrieved from AWS Secrets Manager.
5. CloudWatch collects application logs and monitors configured metrics. CloudWatch alarms can send notifications through Amazon SNS.

The application and database are deployed in private subnets. The load balancer provides the entry point to the application.

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon VPC | Provides the project’s network environment |
| Amazon EC2 | Hosts the Flask application |
| Application Load Balancer | Distributes incoming requests to application instances |
| EC2 Auto Scaling | Maintains the configured application instance capacity |
| Amazon RDS | Stores student records |
| AWS Secrets Manager | Stores and supplies database credentials |
| Amazon CloudWatch | Provides monitoring, dashboards, alarms, and application logs |
| Amazon SNS | Sends alarm notifications by email |
| Amazon S3 | Stores project-related AWS artifacts |

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Displays the Student Portal |
| `/health` | Returns the application health status |
| `/students` | Returns student directory information |

## Security

- The application and database use separate network layers.
- Security groups control traffic between the load balancer, application instances, and database.
- Database credentials are retrieved from AWS Secrets Manager rather than stored directly in the application code.
- The application connects to the database using TLS.
- Application logs are sent to Amazon CloudWatch Logs.

**Note:** Do not commit passwords, secret values, private keys, or other credentials to this repository.

## Monitoring and Logging

The project includes a CloudWatch dashboard with application and infrastructure metrics.

Configured alarms include:

- High EC2 CPU utilization
- High RDS database connections
- Application Load Balancer 5xx errors

Alarm notifications are configured through Amazon SNS. Application logs are delivered to the CloudWatch log group:

`/capstone/application`

## Deployment Overview

The application is hosted on Amazon EC2 and is managed by a systemd service.

The deployment requires:

- An AWS account with access to the services listed above
- The project’s VPC, subnets, security groups, and load balancer
- An EC2 instance with the required application dependencies
- An Amazon RDS database and database credentials stored in Secrets Manager
- The required database TLS certificate on the EC2 instance
- An appropriate EC2 IAM role for accessing AWS services

The application configuration must be adjusted for the deployment environment. Do not publish secret values in this repository.

## Validation

The following items have been verified during the project:

- The application is accessible through the load balancer.
- The application health endpoint responds.
- The student directory is connected to the database.
- The application produces logs in CloudWatch Logs.
- The configured CloudWatch alarms and SNS email subscription are in place.
- The Auto Scaling Group is attached to the load balancer’s target group, with healthy targets observed.

A controlled scaling demonstration and CloudFront deployment are not included in the completed project scope.

## Cost Considerations

AWS resources may incur charges while running, including EC2, the load balancer, RDS, CloudWatch, Secrets Manager, SNS, and VPC endpoints.

Actual costs depend on the AWS Region, resource configuration, usage, and time resources remain active. Review the AWS Billing and Cost Management console and the project budget before leaving resources running.

## Project Status

This repository documents the AWS capstone project and its application code. Updating files in GitHub does not automatically update the application running on EC2.

## Author

Vinushadevi Vairavan.
