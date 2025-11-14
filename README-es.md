# SSH Tunnel Manager 🚀 (Español)

![Versión](https://img.shields.io/badge/versión-1.0-blue)
![Python](https://img.shields.io/badge/python-3.9%2B-green)
![Licencia](https://img.shields.io/badge/licencia-MIT-lightgrey)
![Plataforma](https://img.shields.io/badge/plataforma-Windows%2010%2F11-lightgrey)

Una aplicación de escritorio profesional para gestionar túneles SSH inversos con una interfaz gráfica intuitiva. Perfecta para desarrolladores, administradores de sistemas y cualquier persona que necesite acceso remoto seguro a servicios locales.

## ✨ Características

- **🌐 Túneles SSH Inversos** - Configuración fácil de túneles SSH `-R`
- **🎯 Gestión Visual** - Interfaz nativa de Windows para gestionar múltiples túneles
- **🔍 Auto-detección** - Carga automática de hosts desde config SSH
- **🌍 Multi-idioma** - Soporte para inglés y español
- **🔄 Monitoreo en Tiempo Real** - Actualizaciones de estado en vivo
- **💼 Integración con Bandeja** - Funciona discretamente en segundo plano
- **🔒 Seguro** - Usa autenticación por claves SSH
- **🚀 Gestión con Un Clic** - Iniciar/detener túneles con un solo clic

## 📸 Capturas de Pantalla

![screenshot1](screenshots/screenshot1.png)
![screenshot2](screenshots/screenshot2.png)

## 📋 Requisitos del Sistema

### Software Requerido
- **Python**: 3.9 o superior
- **Cliente SSH**: OpenSSH instalado y en PATH
- **Sistema Operativo**: Windows 10/11

### Dependencias Python
```bash
pip install PySide6 paramiko psutil
```

## 🚀 Instalación

### Método 1: Desde Código Fuente
```bash
# Clonar o descargar el repositorio
git clone https://github.com/daniscript18/ssh-tunnel-manager
cd ssh-tunnel-manager

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
python ssh_tunnel_manager.py
```

### Método 2: Ejecutable Pre-compilado
Descargar `SSHTunnelManager.exe` desde [Releases] y ejecutar directamente.

## ⚙️ Configuración

### 1. Configuración SSH Básica

**Archivo:** `C:\Users\<usuario>\.ssh\config` (Windows)

```ssh-config
# Ejemplo de configuración para servidor VPS
Host my-vps
    HostName 192.168.1.100
    User ubuntu
    Port 22
    IdentityFile ~/.ssh/id_rsa
    ServerAliveInterval 60
    ServerAliveCountMax 3

# Ejemplo para servicio cloud
Host aws-server
    HostName ec2-xx-xx-xx-xx.compute-1.amazonaws.com
    User ec2-user
    IdentityFile ~/.ssh/aws-key.pem

# Configuración para múltiples hosts
Host dev-server
    HostName dev.example.com
    User developer
    Port 2222

Host prod-server
    HostName prod.example.com
    User admin
```

### 2. Configuración del Servidor SSH

Para permitir reenvío de puertos, edita `/etc/ssh/sshd_config` en el servidor:

```bash
# Habilitar reenvío de puertos remoto
GatewayPorts yes
AllowTcpForwarding yes
ClientAliveInterval 30
ClientAliveCountMax 3

# Opciones de seguridad recomendadas
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
```

Reiniciar servicio SSH después de los cambios:
```bash
sudo systemctl restart sshd
```

## 🎯 Uso

### Iniciar un Nuevo Túnel

1. **Seleccionar Host SSH** del menú desplegable (cargado desde tu config SSH)
2. **Configurar Puertos**:
   - **Puerto Remoto**: Puerto en el servidor VPS
   - **Puerto Local**: Puerto en tu máquina local
3. **Hacer clic en "Iniciar Túnel"**

### Ejemplos de Casos de Uso

#### 🎮 Servidor de Minecraft
```
Host: my-vps
Puerto Remoto: 25565
Puerto Local: 25565
```

#### 🌐 Desarrollo Web
```
Host: my-vps  
Puerto Remoto: 8080
Puerto Local: 3000
```

#### 🗄️ Acceso a Base de Datos
```
Host: my-vps
Puerto Remoto: 5432
Puerto Local: 5432
```

### Gestión de Túneles Activos

- **Ver Estado**: Lista en tiempo real de túneles activos
- **Detener Individual**: Seleccionar y detener túneles específicos
- **Detener Todos**: Terminar todos los túneles a la vez
- **Bandeja del Sistema**: Monitorear y controlar desde la bandeja

## 🔧 Solución de Problemas

### Problemas Comunes

#### ❌ Cliente SSH no encontrado
**Solución:** Instalar Cliente OpenSSH mediante Características de Windows

#### ❌ Permiso denegado (clave pública)
**Solución:** Verificar configuración y permisos de clave SSH

#### ❌ Tiempo de conexión agotado
**Solución:** Verificar conectividad del servidor y configuraciones de firewall

#### ❌ Dirección ya en uso
**Solución:** Puerto ocupado, elegir un puerto remoto diferente

## 📦 Compilación

### Usando PyInstaller
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "SSHTunnelManager" --icon=icon.ico --add-data "icon.ico;." ssh_tunnel_manager.py
```

## 🏗️ Arquitectura

### Componentes Principales
- **TunnelManager**: Lógica principal de gestión de túneles
- **TunnelApp**: GUI nativa de Windows con PySide6
- **SSH Config Parser**: Detección automática de hosts
- **Process Manager**: Manejo robusto de procesos con psutil

## 🔒 Seguridad

### Mejores Prácticas
1. **Usar Claves SSH** en lugar de contraseñas
2. **Puertos no estándar** para servicios públicos
3. **Reglas de firewall** restrictivas
4. **Actualizaciones regulares** de componentes SSH
5. **Monitorear logs** de conexión

## 🌍 Soporte Multi-idioma

La aplicación soporta tanto inglés como español. Usa el selector de idioma en la interfaz principal para cambiar entre idiomas.

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Siéntete libre de enviar Pull Requests.

1. Haz fork del proyecto
2. Crea tu rama de feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Distribuido bajo Licencia MIT. Ver `LICENSE` para más información.

## 🆘 Soporte

Si encuentras problemas:

1. Revisa la sección de solución de problemas
2. Verifica tu configuración SSH
3. Asegúrate de que los puertos no estén bloqueados por firewall
4. Abre un issue con información detallada

## 📞 Contacto

- 📧 Email: daniscript18@outlook.com
- 😃 Discord: daniscript18
- 🐛 Issues: [GitHub Issues](https://github.com/daniscript18/ssh-tunnel-manager/issues)

---

**¡Recuerda!** Los túneles SSH son poderosos pero requieren configuración de seguridad adecuada. Siempre sigue las mejores prácticas. 🛡️
