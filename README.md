# 🛒 Mini Electronics Shop – AWS Cloud Project

**A Cloud-Based E-Commerce Application Using Amazon Web Services**

## 1. Project Overview

Mini Electronics Shop is an e-commerce web application developed using Python Flask and deployed on AWS.

Customers can browse electronic products, add products to their shopping cart, update quantities, remove items, and place orders.

The application uses AWS services for hosting, database storage, load balancing, auto scaling, monitoring, and order email notifications.

## 2. Project Objectives

- Develop an online electronics shopping application.
- Deploy the Flask application on AWS EC2.
- Configure AWS networking and security.
- Connect the application to Amazon RDS.
- Implement load balancing and auto scaling.
- Configure automated order email notifications.
- Maintain source code and documentation using GitHub.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML, CSS, JavaScript | Frontend |
| MySQL | Database |
| Ubuntu Linux | Server operating system |
| Gunicorn | Python application server |
| Nginx | Web server and reverse proxy |
| Git | Version control |
| GitHub | Source code repository |

## 4. AWS Services

| AWS Service | Purpose |
|---|---|
| Amazon EC2 | Application hosting |
| Amazon VPC | Network infrastructure |
| IAM | Access management |
| Amazon RDS | MySQL database |
| Amazon S3 | Product image storage |
| AWS Lambda | Order notification processing |
| Amazon SNS | Email notifications |
| Application Load Balancer | Traffic distribution |
| Auto Scaling | EC2 capacity management |
| CloudWatch | Monitoring |

## 5. Project Folder Structure

```text
MiniElectronicsShop/
│
├── static/
│   ├── css/
│   └── images/
│
├── templates/
│   ├── index.html
│   └── cart.html
│
├── project-documentation/
│   ├── PROJECT-SUMMARY.md
│   ├── AWS-SERVICES-IMPLEMENTED.md
│   ├── ARCHITECTURE.md
│   └── screenshots/
│
├── .gitignore
├── README.md
├── app.py
└── requirements.txt
```

**Important files:**

- `app.py` – Flask application and backend logic.
- `templates/` – HTML templates.
- `static/` – CSS and image files.
- `requirements.txt` – Python dependencies.
- `.gitignore` – Files excluded from Git tracking.
- `README.md` – Project documentation.

## 6. AWS Networking Components

| Component | Name |
|---|---|
| VPC | MiniElectronics-VPC |
| Internet Gateway | MiniElectronics-IGW |
| Public Route Table | Mini-Public-RT |
| Private Route Table | Mini-Private-RT |
| Public Subnets | Mini-Public-Subnet-1, Mini-Public-Subnet-2 |
| Private Subnets | Mini-Private-Subnet-1, Mini-Private-Subnet-2 |

**Basic networking flow:**

Create a VPC → Create subnets → Attach Internet Gateway → Configure route table → Create security group → Launch EC2 instance.

## 7. EC2 Configuration

**Instance Name:** `MiniElectronics-WebServer`

The EC2 instance runs Ubuntu and hosts the Flask application.

### Connect to EC2 using SSH

```bash
ssh -i "MiniElectronics-WebServer.pem" ubuntu@EC2_PUBLIC_IP
```

Replace `EC2_PUBLIC_IP` with the current public IP address.

## 8. Linux Commands Used

### Update packages

```bash
sudo apt update
sudo apt upgrade -y
```

### Install required packages

```bash
sudo apt install python3 python3-pip python3-venv git -y
```

### Check versions

```bash
python3 --version
git --version
```

### Common Linux commands

```bash
pwd
ls -l
cd ~/MiniElectronicsShop
mkdir folder-name
cp source-file destination-file
mv old-name new-name
rm filename
sudo su -
```

## 9. Git and GitHub Configuration

**GitHub Repository:**

https://github.com/damini-2205/MiniElectronicsShop

### Configure Git identity

```bash
git config --global user.name "YOUR_GITHUB_USERNAME"
git config --global user.email "YOUR_GITHUB_EMAIL"
```

### Clone repository

```bash
git clone https://github.com/damini-2205/MiniElectronicsShop.git
cd MiniElectronicsShop
```

### Common Git commands

```bash
git status
git add README.md
git commit -m "Update project documentation"
git push origin main
git pull origin main
git fetch origin
git config --global --list
```

### Git workflow

1. Make changes to the project.
2. Check modified files using `git status`.
3. Stage the required files.
4. Commit the changes.
5. Push changes to GitHub.

## 10. Python Virtual Environment

### Create virtual environment

```bash
python3 -m venv venv
```

### Activate virtual environment

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Deactivate virtual environment

```bash
deactivate
```

## 11. Gunicorn Configuration

Gunicorn is used to run the Flask application in production.

### Test Gunicorn

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

### Production command

```bash
/root/MiniElectronicsShop/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:5000 app:app
```

Gunicorn runs locally on port 5000, while Nginx handles incoming HTTP requests.

## 12. Nginx Configuration

Nginx acts as a reverse proxy between users and Gunicorn.

### Install Nginx

```bash
sudo apt install nginx -y
```

### Start and enable Nginx

```bash
sudo systemctl start nginx
sudo systemctl enable nginx
```

### Check Nginx status

```bash
sudo systemctl status nginx
```

### Configuration file

```text
/etc/nginx/sites-available/minielectronics
```

### Test and reload Nginx

```bash
sudo nginx -t
sudo systemctl reload nginx
```

## 13. Systemd Service Configuration

Systemd manages the Flask application in the background.

**Service file:**

```text
/etc/systemd/system/minielectronics.service
```

### Service management commands

```bash
sudo systemctl daemon-reload
sudo systemctl enable minielectronics
sudo systemctl start minielectronics
sudo systemctl status minielectronics
sudo systemctl restart minielectronics
```

### View application logs

```bash
sudo journalctl -u minielectronics -f
```

## 14. Application Security

The application uses environment variables to manage sensitive configuration.

### Generate a Flask secret key

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### Protect the environment file

```bash
chmod 600 .env
```

**Security practices:**

- Store application credentials in `.env`.
- Exclude `.env` from Git tracking.
- Do not upload passwords, private keys, or AWS credentials to GitHub.
- Keep Gunicorn port 5000 inaccessible from the public internet.

## 15. Application Workflow

```text
Customer
   |
   v
Open Mini Electronics Shop
   |
   v
Browse Products
   |
   v
Add Products to Cart
   |
   v
Update Cart / Checkout
   |
   v
Place Order
   |
   v
Save Order in Amazon RDS
   |
   v
Lambda Function
   |
   v
Amazon SNS
   |
   v
Email Notification
```

Shopping cart information is maintained using Flask sessions.

## 16. Application Load Balancer and Auto Scaling

### Application Load Balancer

- Name: `MiniElectronics-ALB`
- Listener: HTTP port 80
- Target Group: `MiniElectronics-TG`
- Health Check Path: `/`

### Auto Scaling Group

- Name: `MiniElectronics-ASG`
- Launch Template: `MiniElectronics-Launch-Template`
- Minimum Capacity: 2
- Desired Capacity: 2
- Maximum Capacity: 4
- Target Tracking CPU Utilization: 50%

## 17. Amazon RDS Database

Amazon RDS MySQL stores application product and order information.

- DB Instance: `mini-electronics-db`
- Database Name: `minielectronics`
- Engine: MySQL

A manual snapshot named `MiniElectronics-DB-Final-Backup` was created and verified as Available.

## 18. AWS Lambda and SNS Notifications

After a successful order:

1. Flask saves the order in RDS.
2. Flask asynchronously invokes Lambda.
3. Lambda publishes the notification to SNS.
4. SNS sends an email to the confirmed subscriber.

**Resources:**

- Lambda: `MiniElectronics-Order-Notification`
- SNS Topic: `MiniElectronics-Order-Notifications`

## 19. CloudWatch Monitoring

CloudWatch monitors the AWS infrastructure.

- Dashboard: `MiniElectronics-Monitoring-Dashboard`
- EC2 CPU utilization monitoring.
- High CPU utilization alarm.
- Auto Scaling CPU monitoring.

## 20. Amazon S3 Configuration

- Bucket: `mini-electronics-shop-images-2026`
- Region: `us-east-1`
- Folder: `products/`

The S3 bucket and products folder have been created. Product image upload and application integration are remaining.

## 21. Backup and Recovery

- Maintain source code in GitHub.
- Keep a separate local project copy.
- Use EC2 AMIs and EBS snapshots for instance recovery.
- Maintain RDS snapshots for database recovery.
- Verify backups before deleting AWS resources.

## 22. Application Testing

| Test | Result |
|---|---|
| Open application through EC2 public IP | Completed |
| Open application through ALB DNS | Completed |
| Display products | Completed |
| Add and update cart items | Completed |
| Remove cart items | Completed |
| Checkout and place orders | Completed |
| Save product and order data in RDS | Completed |
| Receive order email notification | Completed |
| Test Auto Scaling | Completed |

## 23. Project Documentation

Additional documentation and screenshots are available in:

```text
project-documentation/
```

- `PROJECT-SUMMARY.md`
- `AWS-SERVICES-IMPLEMENTED.md`
- `ARCHITECTURE.md`
- `screenshots/`

## 24. Project Status

**Completed:**

- Flask application deployment.
- AWS VPC and EC2 configuration.
- RDS database integration.
- Shopping cart and checkout.
- Lambda and SNS email notifications.
- Application Load Balancer.
- Auto Scaling Group.
- CloudWatch monitoring.
- RDS snapshot backup.
- GitHub documentation.

**Remaining:**

- Upload six product images to S3.
- Integrate S3 images with Flask.
- Verify product images on the website.
- Update final project screenshots and documentation.

## 25. Conclusion

Mini Electronics Shop demonstrates how to develop and deploy an e-commerce application using Python Flask and AWS.

The project provides practical experience with Linux commands, Git and GitHub, EC2 deployment, networking, database integration, load balancing, auto scaling, monitoring, backup, and automated email notifications.

**GitHub Repository:**  
https://github.com/damini-2205/MiniElectronicsShop

**AWS Region:** US East (N. Virginia) – us-east-1
