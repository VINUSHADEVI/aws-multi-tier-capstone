# AWS Multi-Tier Web Application — Cost Estimate

## 1. Project Information

- Project Name: AWS Multi-Tier Web Application
- AWS Region: Asia Pacific (Mumbai)
- Region Code: ap-south-1
- Currency: USD
- Billing Period: 730 hours per month
- Estimate Type: Estimated monthly AWS infrastructure cost

## 2. Monthly Cost Estimation

| AWS Service | Configuration / Usage Assumption | Estimated Monthly Cost (USD) |
|---|---|---:|
| Amazon EC2 | 2 Linux t3.micro instances, 730 hours each | $16.35 |
| Application Load Balancer | 1 ALB, 730 hours | $17.45 |
| Amazon RDS | MySQL, db.t4g.micro, Single-AZ, 20 GiB gp2 | $17.95 |
| NAT Gateway | Not created | $0.00 |
| Amazon S3 | Approximately 15.29 MiB storage | $0.01 |
| Amazon CloudFront | Not created | $0.00 |
| Amazon CloudWatch | 3 alarms, 1 dashboard and application logs | $3.30 |
| Other | Secrets Manager, SNS, EBS snapshots and VPC endpoints | $22.47 |
| **TOTAL** | **Estimated monthly infrastructure cost** | **$77.53** |

## 3. Other Services Breakdown

The Other category includes:

| Service | Configuration |
|---|---|
| AWS Secrets Manager | 1 secret |
| Amazon SNS | 1 notification topic: capstone-alerts |
| EBS Snapshots | 2 snapshots, approximately 1.71 GiB and 1.72 GiB |
| VPC Endpoints | 1 S3 Gateway endpoint and 2 Interface endpoints |

Estimated combined monthly cost: $22.47 USD.

## 4. Cost Summary

| Description | Estimated Cost |
|---|---:|
| Monthly Cost | $77.53 USD |
| Annual Cost | $930.36 USD |

## 5. Estimation Assumptions

1. The estimate uses the Asia Pacific (Mumbai) AWS Region.
2. EC2 and ALB usage is estimated using 730 hours per month.
3. RDS is estimated using a Single-AZ MySQL configuration.
4. NAT Gateway and CloudFront are not included because they were not created.
5. S3 cost is based on the recorded storage usage.
6. CloudWatch cost includes the configured alarms, dashboard and application logs.
7. Other includes Secrets Manager, SNS, EBS snapshots and VPC endpoints.
8. Actual AWS charges may vary depending on usage, data transfer, storage, requests and applicable pricing.

## 6. Conclusion

The estimated monthly infrastructure cost for the AWS Multi-Tier Web Application is **$77.53 USD**, with an estimated annual cost of **$930.36 USD**.

This estimate provides an overview of the expected AWS infrastructure expenses for the project in the Mumbai Region.
