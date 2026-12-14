# 🛒 Mini Electronics Shop – AWS Cloud Project

**A Cloud-Based E-Commerce Application Using Amazon Web Services**

[![AWS](https://img.shields.io/badge/Cloud-AWS-orange)](https://aws.amazon.com/)
[![Python](https://img.shields.io/badge/Language-Python-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask-black)](https://flask.palletsprojects.com/)
[![Ubuntu](https://img.shields.io/badge/OS-Ubuntu-E95420)](https://ubuntu.com/)
[![GitHub](https://img.shields.io/badge/Version%20Control-GitHub-black)](https://github.com/)

---

## 📌 1. Project Overview

Mini Electronics Shop is a cloud-based e-commerce web application developed using Python Flask and deployed on Amazon Web Services (AWS).

The application allows users to browse electronic products, search and filter products, add items to their shopping cart, update quantities, remove products, and view cart totals.

The project demonstrates how to develop, deploy, host, and manage a web application using AWS cloud infrastructure.

The application is hosted on an Amazon EC2 instance using Ubuntu Linux, Gunicorn, and Nginx.

## 🎯 2. Project Objectives

- Develop a functional online electronics shopping application.
- Deploy the application on AWS EC2.
- Configure a custom AWS VPC.
- Create public and private subnets.
- Configure Internet Gateway and route tables.
- Configure EC2 security groups.
- Deploy Flask using Gunicorn.
- Configure Nginx as a reverse proxy.
- Manage application source code using Git and GitHub.
- Integrate AWS services for database, storage, notifications, monitoring, and scalability.

## 🛠️ 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML | Web page structure |
| CSS | Website styling |
| Ubuntu Linux | Server operating system |
| Git | Version control |
| GitHub | Source code repository |
| Gunicorn | Python WSGI server |
| Nginx | Web server and reverse proxy |
| PyMySQL | MySQL database connectivity |
| python-dotenv | Environment variable management |

## ☁️ 4. AWS Services

| AWS Service | Purpose | Project Status |
|---|---|---|
| Amazon EC2 | Application hosting | Completed |
| Amazon VPC | Network isolation | Completed |
| Public Subnets | Public network access | Completed |
| Private Subnets | Private network segmentation | Completed |
| Internet Gateway | Internet connectivity | Completed |
| Route Tables | Network traffic routing | Completed |
| Security Groups | Network access control | Completed |
| Amazon RDS | MySQL database | Upcoming |
| Amazon S3 | Product image storage | Upcoming |
| IAM | Access management | Upcoming |
| Amazon SNS | Order notifications | Upcoming |
| Application Load Balancer | Traffic distribution | Upcoming |
| Auto Scaling | Automatic EC2 scaling | Upcoming |
| CloudWatch | Monitoring and alerts | Upcoming |
| Route 53 | DNS management | Upcoming |
| AWS Certificate Manager | HTTPS certificates | Upcoming |

## 🏗️ 5. Project Folder Structure

```text
MiniElectronicsShop/
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── images/
│
├── templates/
│   ├── index.html
│   └── cart.html
│
├── .gitignore
├── README.md
├── app.py
└── requirements.txt
```

**Important files:**

- `app.py` – Flask application and backend logic.
- `templates/` – HTML templates.
- `static/css/` – Website stylesheets.
- `static/images/` – Product images.
- `requirements.txt` – Python dependencies.
- `.gitignore` – Files excluded from Git tracking.
- `README.md` – Project documentation.

## 🌐 6. AWS VPC Configuration

**VPC Details**

| Configuration | Value |
|---|---|
| VPC Name | MiniElectronics-VPC |
| AWS Region | us-east-1 |
| Region Name | US East (N. Virginia) |
| IPv4 CIDR | 10.0.0.0/16 |

### Public Subnets

| Subnet Name | Availability Zone | CIDR |
|---|---|---|
| Mini-Public-Subnet-1 | us-east-1a | 10.0.1.0/24 |
| Mini-Public-Subnet-2 | us-east-1b | 10.0.2.0/24 |

### Private Subnets

| Subnet Name | Availability Zone | CIDR |
|---|---|---|
| Mini-Private-Subnet-1 | us-east-1a | 10.0.11.0/24 |
| Mini-Private-Subnet-2 | us-east-1b | 10.0.12.0/24 |

### Networking Components

| Component | Name | Purpose |
|---|---|---|
| VPC | MiniElectronics-VPC | Isolated network |
| Internet Gateway | MiniElectronics-IGW | Internet connectivity |
| Public Route Table | Mini-Public-RT | Public subnet routing |
| Private Route Table | Mini-Private-RT | Private subnet routing |

**Routing Configuration**

- Public subnets use a default route (`0.0.0.0/0`) to the Internet Gateway.
- Private subnets currently have only the local VPC route.
- Both public subnets are associated with the public route table.
- Both private subnets are associated with the private route table.

## 🖥️ 7. EC2 Configuration

| Configuration | Value |
|---|---|
| Instance Name | MiniElectronics-WebServer |
| Operating System | Ubuntu |
| Instance Type | t3.micro |
| Storage | 8 GB gp3 |
| VPC | MiniElectronics-VPC |
| Subnet | Mini-Public-Subnet-1 |
| Security Group | MiniEC2-SG |
| Key Pair | MiniElectronics-Key |

### Security Group Rules

| Type | Protocol | Port | Source |
|---|---|---|---|
| SSH | TCP | 22 | My IP |
| HTTP | TCP | 80 | 0.0.0.0/0 |

**Security Notes**

- SSH access is restricted to the user's IP address.
- HTTP access is allowed through port 80.
- Port 5000 is not publicly exposed.
- Gunicorn listens only on the EC2 instance's loopback interface.

## 🐧 8. Linux Commands Used

### Update Linux Packages

```bash
sudo apt update
sudo apt upgrade -y
```

### Install Required Packages

```bash
sudo apt install python3 python3-pip python3-venv git -y
```

### Check Installed Versions

```bash
python3 --version
git --version
```

### Navigate to Project Directory

```bash
cd ~/MiniElectronicsShop
```

### Switch to Root User

```bash
sudo su -
```

### List Project Files

```bash
ls -l
```

## 🔐 9. Connect to EC2 Using SSH

SSH connection is established from Windows Git Bash using the EC2 key pair.

```bash
ssh -i "MiniElectronics-WebServer.pem" ubuntu@EC2_PUBLIC_IP
```

Replace `EC2_PUBLIC_IP` with the current public IP address of the EC2 instance.

## 🐙 10. Git and GitHub Configuration

**GitHub Repository**

https://github.com/damini-2205/MiniElectronicsShop

The application source code is maintained in GitHub for version control and remote access.

### Clone Repository

```bash
git clone https://github.com/damini-2205/MiniElectronicsShop.git
```

### Common Git Commands

```bash
git status
git add .
git commit -m "Update project files"
git push origin main
git pull origin main
```

### Configure Git Identity

```bash
git config --global user.name "YOUR_GITHUB_USERNAME"
git config --global user.email "YOUR_GITHUB_EMAIL"
```

### View Git Configuration

```bash
git config --global --list
```

### Git Workflow

1. Develop and test application changes locally.
2. Stage the modified files.
3. Commit the changes.
4. Push the changes to GitHub.
5. Pull the latest code on EC2 when required.

**Documentation Management:** The README documentation is maintained directly through the GitHub web editor. The local README copy is not used for routine documentation updates.

## 🐍 11. Python Virtual Environment

A Python virtual environment is used to isolate application dependencies.

### Create Virtual Environment

```bash
python3 -m venv venv
```

### Activate Virtual Environment

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Deactivate Virtual Environment

```bash
deactivate
```

## 📦 12. Python Dependencies

The `requirements.txt` file contains:

```text
Flask
PyMySQL
python-dotenv
```

Install Gunicorn:

```bash
pip install gunicorn
```

## 🚀 13. Gunicorn Configuration

Gunicorn is a Python WSGI HTTP server used to run the Flask application.

### Test Gunicorn

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

### Production Configuration

The systemd service uses:

```bash
/root/MiniElectronicsShop/venv/bin/gunicorn \
--workers 3 \
--bind 127.0.0.1:5000 \
app:app
```

**Why Gunicorn?**

- Runs the Flask application in production.
- Supports multiple worker processes.
- Works with Nginx as a reverse proxy.
- Runs as a managed background service through systemd.

## 🌍 14. Nginx Configuration

Nginx is configured as a reverse proxy in front of Gunicorn.

### Install Nginx

```bash
sudo apt install nginx -y
```

### Start Nginx

```bash
sudo systemctl start nginx
```

### Enable Nginx at Boot

```bash
sudo systemctl enable nginx
```

### Configuration File

```text
/etc/nginx/sites-available/minielectronics
```

### Nginx Configuration

```nginx
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Enable Nginx Configuration

```bash
sudo ln -s /etc/nginx/sites-available/minielectronics /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default
```

### Test and Restart Nginx

```bash
sudo nginx -t
sudo systemctl restart nginx
sudo systemctl status nginx
```

## ⚙️ 15. Systemd Service Configuration

A systemd service is configured to manage the Gunicorn application process.

**Service File**

```text
/etc/systemd/system/minielectronics.service
```

### Service Configuration

```ini
[Unit]
Description=Gunicorn service for Mini Electronics Shop
After=network.target

[Service]
User=root
Group=www-data
WorkingDirectory=/root/MiniElectronicsShop
EnvironmentFile=/root/MiniElectronicsShop/.env
ExecStart=/root/MiniElectronicsShop/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:5000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

### Service Management Commands

```bash
sudo systemctl daemon-reload
sudo systemctl enable minielectronics
sudo systemctl start minielectronics
sudo systemctl status minielectronics
sudo systemctl restart minielectronics
```

**Benefits**

- Runs Gunicorn in the background.
- Starts the application automatically after EC2 reboot.
- Restarts the application if the service fails.
- Allows application management through systemctl.

## 🔒 16. Application Security

The Flask application uses an environment variable for its secret key.

### Generate a Random Secret Key

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### Environment File

The `.env` file is stored on the EC2 instance and contains the Flask secret key.

Example structure:

```text
SECRET_KEY=YOUR_RANDOM_SECRET_KEY
```

Never place the actual secret key in this documentation.

### Protect the Environment File

```bash
chmod 600 .env
```

### Security Measures Implemented

- Flask secret key stored in an environment variable.
- Environment variables loaded through systemd.
- `.env` excluded from Git tracking.
- `venv/` excluded from Git tracking.
- Public access to Gunicorn port 5000 removed.
- Nginx accepts public HTTP traffic on port 80.

**Important:** Never upload `.env`, passwords, private keys, AWS credentials, or other secrets to GitHub.

## 🛍️ 17. Application Features

The Mini Electronics Shop application currently supports:

- Display electronic products.
- Search products.
- Filter products.
- Add products to shopping cart.
- Increase product quantities.
- Decrease product quantities.
- Remove products from cart.
- Calculate cart subtotal and total.
- Display an empty cart message.

### Sample Products

| Product | Price |
|---|---:|
| Dell Inspiron Laptop | ₹55,000 |
| Samsung Smartphone | ₹25,000 |
| Wireless Headphones | ₹2,500 |
| Smartwatch | ₹4,000 |
| Mechanical Keyboard | ₹3,000 |
| Digital Camera | ₹35,000 |

**Current Application Data:** The product catalogue is currently maintained in the Flask application, and shopping cart information is maintained using Flask sessions. Persistent database storage will be introduced through Amazon RDS.

## 🔄 18. Application Architecture

### Current Architecture

```text
              USER
                |
                v
          Web Browser
                |
                v
       EC2 Public IP - Port 80
                |
                v
              NGINX
                |
                v
       GUNICORN - Port 5000
       (127.0.0.1)
                |
                v
        FLASK APPLICATION
                |
                v
       HTML Templates and CSS
                |
                v
          Shopping Cart
```

### Planned Architecture

```text
                USERS
                  |
                  v
          Route 53 / DNS
                  |
                  v
       Application Load Balancer
                  |
                  v
            EC2 Auto Scaling
                  |
                  v
          Flask Application
                  |
          +-------+-------+
          |       |       |
          v       v       v
         RDS     S3      SNS
       MySQL   Images  Notifications
                  |
                  v
             CloudWatch
```

The planned architecture will be implemented as the project progresses.

## 📊 19. Project Progress

### Completed Tasks

- [x] Created custom VPC.
- [x] Created two public subnets.
- [x] Created two private subnets.
- [x] Created and attached Internet Gateway.
- [x] Configured public and private route tables.
- [x] Created EC2 security group.
- [x] Launched EC2 instance.
- [x] Connected to EC2 using SSH.
- [x] Installed Python and Git.
- [x] Cloned GitHub repository.
- [x] Created Python virtual environment.
- [x] Installed Flask dependencies.
- [x] Installed and configured Gunicorn.
- [x] Installed and configured Nginx.
- [x] Created systemd service.
- [x] Configured Flask secret key using environment variables.
- [x] Restricted public access to port 5000.
- [x] Deployed Flask application on EC2.
- [x] Tested website and shopping cart.
- [x] Configured GitHub source code repository.
- [x] Created project documentation.

### Upcoming Tasks

- [ ] Create Amazon RDS MySQL database.
- [ ] Create RDS DB subnet group.
- [ ] Configure database security group.
- [ ] Connect Flask application to RDS.
- [ ] Store products and orders in RDS.
- [ ] Integrate Amazon S3 for product images.
- [ ] Create IAM role for EC2 access to S3.
- [ ] Integrate Amazon SNS for order notifications.
- [ ] Create Application Load Balancer.
- [ ] Configure EC2 Auto Scaling Group.
- [ ] Configure CloudWatch monitoring and alarms.
- [ ] Configure Route 53.
- [ ] Configure HTTPS using AWS Certificate Manager.

## 💾 20. Backup and Recovery Plan

To protect the project against accidental resource deletion or failure:

- Maintain application source code in GitHub.
- Keep a separate local copy of important application files.
- Create EC2 AMI backups when appropriate.
- Create EBS snapshots for important volumes.
- Maintain backups of database data after RDS integration.
- Avoid storing credentials and private keys in the repository.

## 🧪 21. Application Testing

The following tests have been performed:

| Test | Expected Result | Status |
|---|---|---|
| Open website through EC2 public IP | Website loads | Completed |
| Open homepage | Products displayed | Completed |
| Search products | Matching products displayed | Completed |
| Add product to cart | Product added | Completed |
| Update quantity | Cart quantity updated | Completed |
| Remove product | Product removed | Completed |
| View cart total | Correct total displayed | Completed |
| Nginx reverse proxy | Flask application accessible | Completed |
| Gunicorn systemd service | Service running | Completed |

## 🎓 22. Learning Outcomes

Through this project, the following concepts are being practiced:

- AWS cloud infrastructure.
- VPC and subnet configuration.
- Public and private network design.
- Internet Gateway and route tables.
- EC2 instance management.
- Linux administration.
- SSH connectivity.
- Python Flask application deployment.
- Gunicorn and Nginx configuration.
- systemd service management.
- Git and GitHub version control.
- Application security and environment variables.
- Cloud architecture and scalability.

## 🏁 23. Conclusion

Mini Electronics Shop demonstrates the development and deployment of a Flask-based e-commerce application on Amazon Web Services.

The current implementation uses Amazon EC2, a custom VPC, Ubuntu Linux, Gunicorn, Nginx, and GitHub.

The next development stages will integrate Amazon RDS, S3, IAM, SNS, Application Load Balancer, Auto Scaling, and CloudWatch to build a more scalable, secure, and reliable cloud-based e-commerce application.

---

## 📂 Project Repository

**GitHub:** https://github.com/damini-2205/MiniElectronicsShop

**Cloud Platform:** Amazon Web Services (AWS)

**AWS Region:** US East (N. Virginia) – us-east-1

**Application:** Mini Electronics Shop

**Framework:** Python Flask

**Deployment:** Amazon EC2 + Gunicorn + Nginx

---

*This documentation will be updated as additional AWS services and application features are implemented.*
