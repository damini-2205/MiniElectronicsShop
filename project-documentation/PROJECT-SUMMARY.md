# Mini Electronics Shop – AWS Project

## Project Overview
Mini Electronics Shop is a Flask-based e-commerce application deployed on AWS. Users can browse electronics products, add products to their cart, and place orders.

## Application Features
- Product listing
- Add and update cart items
- Checkout and order placement
- Order data stored in Amazon RDS MySQL
- Email notifications after successful orders

## AWS Deployment
The application runs on Amazon EC2 using Nginx and Gunicorn. An Application Load Balancer distributes incoming traffic across EC2 instances managed by an Auto Scaling Group.

## Monitoring and Backup
- CloudWatch dashboard and alarms for monitoring
- EC2 AMI and EBS snapshots for instance backup
- RDS manual database snapshot

## Source Code
GitHub: https://github.com/damini-2205/MiniElectronicsShop

## Region
US East (N. Virginia) – us-east-1
