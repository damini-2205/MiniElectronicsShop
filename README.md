\# Mini Electronics Shop – AWS Cloud Project



\## 1. Project Overview

Mini Electronics Shop is a cloud-based e-commerce web application developed using Python Flask and deployed on Amazon Web Services (AWS).



Users can browse electronic products, search products, add items to their shopping cart, update quantities, and view cart totals.



\## 2. Project Objectives

\- Develop an online electronics shopping application.

\- Host the application on AWS EC2.

\- Configure VPC and networking.

\- Deploy Flask using Gunicorn and Nginx.

\- Manage source code using Git and GitHub.

\- Integrate AWS services for database, storage, notifications, and scalability.



\## 3. Technologies Used

\- Python

\- Flask

\- HTML and CSS

\- Ubuntu Linux

\- Git and GitHub

\- Gunicorn

\- Nginx



\## 4. AWS Services



| Service | Purpose |

|---|---|

| EC2 | Application hosting |

| VPC | Network isolation |

| Subnets | Network segmentation |

| Internet Gateway | Internet connectivity |

| Security Groups | Network security |

| RDS | Database storage (upcoming) |

| S3 | Product image storage (upcoming) |

| IAM | Access management (upcoming) |

| SNS | Notifications (upcoming) |

| ALB | Load balancing (upcoming) |

| Auto Scaling | Automatic scaling (upcoming) |

| CloudWatch | Monitoring (upcoming) |



\## 5. Project Folder Structure



&#x20;   MiniElectronicsShop/

&#x20;   ├── static/

&#x20;   │   ├── css/

&#x20;   │   └── images/

&#x20;   ├── templates/

&#x20;   │   ├── index.html

&#x20;   │   └── cart.html

&#x20;   ├── .gitignore

&#x20;   ├── README.md

&#x20;   ├── app.py

&#x20;   └── requirements.txt



\## 6. AWS VPC Configuration



VPC Name: MiniElectronics-VPC  

Region: us-east-1 (N. Virginia)  

CIDR: 10.0.0.0/16



\### Public Subnets



| Subnet | Availability Zone | CIDR |

|---|---|---|

| Mini-Public-Subnet-1 | us-east-1a | 10.0.1.0/24 |

| Mini-Public-Subnet-2 | us-east-1b | 10.0.2.0/24 |



\### Private Subnets



| Subnet | Availability Zone | CIDR |

|---|---|---|

| Mini-Private-Subnet-1 | us-east-1a | 10.0.11.0/24 |

| Mini-Private-Subnet-2 | us-east-1b | 10.0.12.0/24 |



\### Networking Components

\- Internet Gateway: MiniElectronics-IGW

\- Public Route Table: Mini-Public-RT

\- Private Route Table: Mini-Private-RT

\- Public subnets have a default route to the Internet Gateway.

\- Private subnets currently have only the local VPC route.



\## 7. EC2 Configuration



Instance Name: MiniElectronics-WebServer



\- Operating System: Ubuntu

\- Instance Type: t3.micro

\- Storage: 8 GB gp3

\- VPC: MiniElectronics-VPC

\- Subnet: Mini-Public-Subnet-1

\- Security Group: MiniEC2-SG

\- Key Pair: MiniElectronics-Key



\### Security Group Rules



| Type | Port | Source |

|---|---|---|

| SSH | 22 | My IP |

| HTTP | 80 | 0.0.0.0/0 |



\## 8. Linux Commands Used



Update packages:



&#x20;   sudo apt update



Upgrade packages:



&#x20;   sudo apt upgrade -y



Install required software:



&#x20;   sudo apt install python3 python3-pip python3-venv git -y



Check Python version:



&#x20;   python3 --version



Check Git version:



&#x20;   git --version



List files:



&#x20;   ls



Navigate to project:



&#x20;   cd \~/MiniElectronicsShop



Switch to root:



&#x20;   sudo su -



\## 9. Connect to EC2



SSH command from Git Bash:



&#x20;   ssh -i "MiniElectronics-WebServer.pem" ubuntu@EC2\_PUBLIC\_IP



\## 10. GitHub Repository



Repository:



https://github.com/damini-2205/MiniElectronicsShop



Clone repository:



&#x20;   git clone https://github.com/damini-2205/MiniElectronicsShop.git



Check repository status:



&#x20;   git status



Stage changes:



&#x20;   git add .



Commit changes:



&#x20;   git commit -m "Update project files"



Push changes:



&#x20;   git push origin main



Pull changes:



&#x20;   git pull origin main



Configure Git identity:



&#x20;   git config --global user.name "damini-2205"

&#x20;   git config --global user.email "YOUR\_GITHUB\_EMAIL"



Check Git identity:



&#x20;   git config --global --list



\## 11. Python Virtual Environment



Create environment:



&#x20;   python3 -m venv venv



Activate environment:



&#x20;   source venv/bin/activate



Install dependencies:



&#x20;   pip install -r requirements.txt



Deactivate environment:



&#x20;   deactivate



\## 12. Python Dependencies



The requirements.txt file contains:



&#x20;   Flask

&#x20;   PyMySQL

&#x20;   python-dotenv



Install Gunicorn:



&#x20;   pip install gunicorn



\## 13. Gunicorn Configuration



Gunicorn runs the Flask application as a WSGI server.



Test command:



&#x20;   gunicorn --bind 0.0.0.0:5000 app:app



Final service uses:



&#x20;   /root/MiniElectronicsShop/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:5000 app:app



\## 14. Nginx Configuration



Install Nginx:



&#x20;   sudo apt install nginx -y



Start Nginx:



&#x20;   sudo systemctl start nginx



Enable Nginx:



&#x20;   sudo systemctl enable nginx



Check Nginx:



&#x20;   sudo systemctl status nginx



Configuration file:



&#x20;   /etc/nginx/sites-available/minielectronics



Nginx configuration:



&#x20;   server {

&#x20;       listen 80;

&#x20;       server\_name \_;



&#x20;       location / {

&#x20;           proxy\_pass http://127.0.0.1:5000;

&#x20;           proxy\_set\_header Host $host;

&#x20;           proxy\_set\_header X-Real-IP $remote\_addr;

&#x20;           proxy\_set\_header X-Forwarded-For $proxy\_add\_x\_forwarded\_for;

&#x20;           proxy\_set\_header X-Forwarded-Proto $scheme;

&#x20;       }

&#x20;   }



Test configuration:



&#x20;   sudo nginx -t



Restart Nginx:



&#x20;   sudo systemctl restart nginx



\## 15. Systemd Service Configuration



Service file:



&#x20;   /etc/systemd/system/minielectronics.service



Purpose:

\- Runs Gunicorn in the background.

\- Starts automatically when the EC2 instance boots.

\- Restarts the application if it fails.



Commands:



&#x20;   sudo systemctl daemon-reload

&#x20;   sudo systemctl enable minielectronics

&#x20;   sudo systemctl start minielectronics

&#x20;   sudo systemctl status minielectronics

&#x20;   sudo systemctl restart minielectronics



\## 16. Application Security



\- Generated a random Flask secret key.

\- Stored the secret key in the .env file.

\- Configured systemd to load environment variables.

\- Added .env and venv/ to .gitignore.

\- Removed public access to port 5000.

\- Allowed public HTTP access through Nginx on port 80.



Generate a secret key:



&#x20;   python3 -c "import secrets; print(secrets.token\_hex(32))"



Protect environment file:



&#x20;   chmod 600 .env



Never upload .env, passwords, private keys, or AWS credentials to GitHub.



\## 17. Application Features



\- Display electronic products.

\- Search and filter products.

\- Add products to shopping cart.

\- Increase or decrease quantities.

\- Remove products from cart.

\- Calculate cart subtotal and total.

\- Display empty cart message.



\### Sample Products



| Product | Price |

|---|---:|

| Dell Inspiron Laptop | ₹55,000 |

| Samsung Smartphone | ₹25,000 |

| Wireless Headphones | ₹2,500 |

| Smartwatch | ₹4,000 |

| Mechanical Keyboard | ₹3,000 |

| Digital Camera | ₹35,000 |



\## 18. Application Architecture



&#x20;   User Browser

&#x20;         |

&#x20;         v

&#x20;   EC2 Public IP (Port 80)

&#x20;         |

&#x20;         v

&#x20;       Nginx

&#x20;         |

&#x20;         v

&#x20;   Gunicorn (127.0.0.1:5000)

&#x20;         |

&#x20;         v

&#x20;   Flask Application

&#x20;         |

&#x20;         v

&#x20;   HTML Templates and Static Files



\## 19. Project Progress



\### Completed Tasks

\- \[x] Custom VPC created.

\- \[x] Public and private subnets created.

\- \[x] Internet Gateway configured.

\- \[x] Route tables configured.

\- \[x] EC2 instance launched.

\- \[x] SSH connection established.

\- \[x] Python and Git installed.

\- \[x] GitHub repository cloned.

\- \[x] Virtual environment configured.

\- \[x] Flask dependencies installed.

\- \[x] Gunicorn configured.

\- \[x] Nginx configured.

\- \[x] Systemd service configured.

\- \[x] Flask secret key secured using environment variables.

\- \[x] Application deployed and tested.

\- \[x] Application code pushed to GitHub.



\### Upcoming Tasks

\- \[ ] Amazon RDS MySQL integration.

\- \[ ] Store products and orders in RDS.

\- \[ ] Amazon S3 integration.

\- \[ ] IAM role for EC2 and S3.

\- \[ ] Amazon SNS order notifications.

\- \[ ] Application Load Balancer.

\- \[ ] EC2 Auto Scaling Group.

\- \[ ] CloudWatch monitoring.

\- \[ ] Route 53 and HTTPS.



\## 20. Conclusion



Mini Electronics Shop demonstrates the deployment of a Flask-based e-commerce application on AWS using EC2, VPC, Linux, Gunicorn, Nginx, and GitHub.



Future development will integrate additional AWS services to improve data persistence, storage, security, monitoring, notifications, and scalability.

