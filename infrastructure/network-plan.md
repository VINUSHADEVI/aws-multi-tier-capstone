# Network Plan

## AWS Region
Asia Pacific (Mumbai) — ap-south-1

## VPC
- Name: capstone-vpc
- CIDR: 10.0.0.0/16

## Application Subnets
| Subnet | CIDR | Availability Zone |
|---|---|---|
| capstone-app-a | 10.0.11.0/24 | ap-south-1a |
| capstone-app-b | 10.0.12.0/24 | ap-south-1b |

## Application and Database Access
- User requests enter through the Application Load Balancer.
- The load balancer forwards requests to the application instances.
- The application connects to Amazon RDS.
- Security groups restrict communication between tiers.
- Database credentials are retrieved from AWS Secrets Manager.

## Notes
This document records the known application subnet and network details. Confirm any additional subnet, route, or gateway details against the AWS console before adding them.
