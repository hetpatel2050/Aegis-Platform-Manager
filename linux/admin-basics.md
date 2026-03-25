# Linux Administration Basics

Standard administration tasks and commands for maintaining the Ubuntu/Debian footprint of the Aegis Platform.

## 1. Package Management & Updates
Keeping the system updated is crucial for security compliance.
```bash
# Update the local package index
sudo apt update

# Upgrade all installed packages to their latest versions
sudo apt upgrade -y

# Remove unused dependencies and clean apt cache
sudo apt autoremove -y
sudo apt clean
```

## 2. Resource Monitoring
Diagnosing performance bottlenecks.
```bash
# Check Disk Space (Human Readable)
df -h

# Find large directories in the root partition
sudo du -sh /* | sort -hr | head -n 5

# Check Memory (RAM) Usage
free -m

# Live CPU and Process viewer
htop
```

## 3. Service Management (Systemd)
Controlling background daemons.
```bash
# Check the status of the web server
systemctl status nginx

# Restart a service after configuration changes
sudo systemctl restart nginx

# Enable a service to start automatically on boot
sudo systemctl enable nginx

# View recent logs for a specific service
journalctl -u nginx -n 50 --no-pager
```

## 4. User and Permission Management
Ensuring the Principle of Least Privilege.
```bash
# Add a new user
sudo adduser jsmith

# Add user to the sudoers (admin) group
sudo usermod -aG sudo jsmith

# Change file ownership recursively
sudo chown -R www-data:www-data /var/www/html
```

## 5. Basic Firewall (UFW)
Securing network ingress.
```bash
# Check UFW Status
sudo ufw status verbose

# Allow SSH and HTTP/HTTPS traffic
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Enable the firewall
sudo ufw enable
```
