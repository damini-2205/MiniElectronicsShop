# AWS Services Implemented

| AWS Service | Implementation |
|---|---|
| Amazon EC2 | Hosts the Flask application |
| Amazon VPC | Custom VPC with public subnets |
| Amazon RDS | MySQL database for products and orders |
| Application Load Balancer | Distributes incoming application traffic |
| Target Group | Registers EC2 instances and checks their health |
| Auto Scaling | Maintains desired EC2 capacity and scales instances |
| Amazon CloudWatch | Dashboard and CPU monitoring alarms |
| AWS Lambda | Processes order notification events |
| Amazon SNS | Sends order confirmation email notifications |
| AWS IAM | Roles and permissions for AWS service access |
| Amazon S3 | Bucket and products folder created; product image upload pending |

## Backup
- EC2 AMI created
- EBS snapshots completed
- RDS manual snapshot created; verify that it reaches Available status
