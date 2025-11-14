# SSH Tunnel Manager 🚀

![Version](https://img.shields.io/badge/version-1.0-blue)
![Python](https://img.shields.io/badge/python-3.9%2B-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)
![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-lightgrey)

A professional desktop application for managing SSH reverse tunnels with an intuitive graphical interface. Perfect for developers, system administrators, and anyone needing secure remote access to local services.

## ✨ Features

- **🌐 SSH Reverse Tunnels** - Easy configuration of SSH `-R` tunnels
- **🎯 Visual Management** - Native Windows interface for managing multiple tunnels
- **🔍 Auto-detection** - Automatic loading of hosts from SSH config
- **🌍 Multi-language** - Support for English and Spanish
- **🔄 Real-time Monitoring** - Live status updates for active tunnels
- **💼 System Tray Integration** - Runs discreetly in background
- **🔒 Secure** - Uses SSH key authentication
- **🚀 One-click Management** - Start/stop tunnels with single clicks

## 📸 Screenshots

![screenshot1](screenshots/screenshot1.png)
![screenshot2](screenshots/screenshot2.png)

## 📋 System Requirements

### Required Software
- **Python**: 3.9 or higher
- **SSH Client**: OpenSSH installed and in PATH
- **Operating System**: Windows 10/11

### Python Dependencies
```bash
pip install PySide6 paramiko psutil
```

## 🚀 Installation

### Method 1: From Source Code
```bash
# Clone or download the repository
git clone https://github.com/daniscript18/ssh-tunnel-manager
cd ssh-tunnel-manager

# Install dependencies
pip install -r requirements.txt

# Run application
python ssh_tunnel_manager.py
```

### Method 2: Pre-compiled Executable
Download `SSHTunnelManager.exe` from [Releases] and run directly.

## ⚙️ Configuration

### 1. Basic SSH Configuration

**File:** `C:\Users\<user>\.ssh\config` (Windows)

```ssh-config
# Example configuration for VPS server
Host my-vps
    HostName 192.168.1.100
    User ubuntu
    Port 22
    IdentityFile ~/.ssh/id_rsa
    ServerAliveInterval 60
    ServerAliveCountMax 3

# Example for cloud service
Host aws-server
    HostName ec2-xx-xx-xx-xx.compute-1.amazonaws.com
    User ec2-user
    IdentityFile ~/.ssh/aws-key.pem

# Configuration for multiple hosts
Host dev-server
    HostName dev.example.com
    User developer
    Port 2222

Host prod-server
    HostName prod.example.com
    User admin
```

### 2. SSH Server Configuration

To allow port forwarding, edit `/etc/ssh/sshd_config` on the server:

```bash
# Enable remote port forwarding
GatewayPorts yes
AllowTcpForwarding yes
ClientAliveInterval 30
ClientAliveCountMax 3

# Recommended security options
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
```

Restart SSH service after changes:
```bash
sudo systemctl restart sshd
```

## 🎯 Usage

### Starting a New Tunnel

1. **Select SSH Host** from the dropdown (loaded from your SSH config)
2. **Configure Ports**:
   - **Remote Port**: Port on the VPS server
   - **Local Port**: Port on your local machine
3. **Click "Start Tunnel"**

### Use Case Examples

#### 🎮 Minecraft Server
```
Host: my-vps
Remote Port: 25565
Local Port: 25565
```

#### 🌐 Web Development
```
Host: my-vps  
Remote Port: 8080
Local Port: 3000
```

#### 🗄️ Database Access
```
Host: my-vps
Remote Port: 5432
Local Port: 5432
```

### Managing Active Tunnels

- **View Status**: Real-time list of active tunnels
- **Stop Individual**: Select and stop specific tunnels
- **Stop All**: Terminate all tunnels at once
- **System Tray**: Monitor and control from system tray

## 🔧 Troubleshooting

### Common Issues

#### ❌ SSH client not found
**Solution:** Install OpenSSH Client through Windows Features

#### ❌ Permission denied (publickey)
**Solution:** Verify SSH key configuration and permissions

#### ❌ Connection timed out
**Solution:** Check server connectivity and firewall settings

#### ❌ Address already in use
**Solution:** Port is occupied, choose a different remote port

## 📦 Compilation

### Using PyInstaller
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "SSHTunnelManager" --icon=icon.ico --add-data "icon.ico;." ssh_tunnel_manager.py
```

## 🏗️ Architecture

### Main Components
- **TunnelManager**: Core tunnel management logic
- **TunnelApp**: Native Windows GUI with PySide6
- **SSH Config Parser**: Automatic host detection
- **Process Manager**: Robust process handling with psutil

## 🔒 Security

### Best Practices
1. **Use SSH Keys** instead of passwords
2. **Non-standard ports** for public services
3. **Restrictive firewall** rules
4. **Regular updates** of SSH components
5. **Monitor connection** logs

## 🌍 Multi-language Support

The application supports both English and Spanish. Use the language selector in the main interface to switch between languages.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit Pull Requests.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

Distributed under MIT License. See `LICENSE` for more information.

## 🆘 Support

If you encounter issues:

1. Check the troubleshooting section
2. Verify your SSH configuration
3. Ensure ports are not blocked by firewall
4. Open an issue with detailed information

## 📞 Contact

- 📧 Email: daniscript18@outlook.com
- 😃 Discord: daniscript18
- 🐛 Issues: [GitHub Issues](https://github.com/daniscript18/ssh-tunnel-manager/issues)

---

**Remember!** SSH tunnels are powerful but require proper security configuration. Always follow best practices. 🛡️
