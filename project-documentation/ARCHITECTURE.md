# Mini Electronics Shop – AWS Architecture

## Application Flow

1. Customer opens the application using the Application Load Balancer URL.
2. The Application Load Balancer forwards traffic to healthy EC2 instances.
3. EC2 instances run the Flask application using Nginx and Gunicorn.
4. The Flask application reads and writes product and order data in Amazon RDS MySQL.
5. After a successful order, the application invokes AWS Lambda.
6. Lambda publishes an order notification to Amazon SNS.
7. SNS sends an email notification to the subscribed email address.

## Architecture Diagram

Customer
   |
   v
Application Load Balancer
   |
   v
Target Group
   |
   v
Auto Scaling Group
   |
   v
EC2 Instances
   |
   v
Flask Application
   |
   +------> Amazon RDS MySQL
   |
   +------> AWS Lambda
                 |
                 v
              Amazon SNS
                 |
                 v
          Email Notification

Amazon CloudWatch monitors the infrastructure.

Amazon S3 is reserved for product images; image upload and application integration are pending.
