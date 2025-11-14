import subprocess
import threading
import time
import paramiko
import os
import sys
import psutil

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QHBoxLayout, QLineEdit, QComboBox, QPushButton, 
    QLabel, QMessageBox, QSystemTrayIcon, QMenu,
    QListWidget, QListWidgetItem, QFileDialog, QGroupBox,
    QFrame, QProgressBar, QSizePolicy
)
from PySide6.QtGui import QIcon, QFont, QPixmap, QPainter
from PySide6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve

# --- [ Función para manejar rutas empaquetadas ] ---
def resource_path(relative_path):
    """Obtiene la ruta absoluta al recurso, funciona para desarrollo y para PyInstaller"""
    try:
        # PyInstaller crea una carpeta temporal y almacena la ruta en _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

# --- [ Sistema de Internacionalización ] ---
class Translator:
    def __init__(self):
        self.languages = {
            'en': self._english_strings(),
            'es': self._spanish_strings()
        }
        self.current_lang = 'en'
    
    def _english_strings(self):
        return {
            # Window and Application
            'app_title': "SSH Tunnel Manager",
            'quit': "Exit",
            'show_window': "Show Window",
            
            # SSH Configuration Group
            'ssh_config': "SSH Configuration",
            'config_file': "Config File:",
            'browse': "Browse...",
            
            # Tunnel Configuration Group
            'tunnel_config': "Tunnel Configuration",
            'ssh_host': "SSH Host:",
            'remote_port': "Remote Port:",
            'local_port': "Local Port:",
            'start_tunnel': "Start Tunnel",
            'no_hosts': "No hosts found in config file",
            'no_hosts_available': "No Hosts Available",
            
            # Active Tunnels Group
            'active_tunnels': "Active Tunnels",
            'no_active_tunnels': "No active tunnels",
            'active_tunnels_count': "Active tunnels: {}",
            'stop_selected': "Stop Selected Tunnel",
            'stop_all': "Stop All Tunnels",
            
            # Status Messages
            'ready': "Ready - Loaded {} SSH hosts",
            'config_updated': "Configuration updated - Loaded {} SSH hosts",
            'establishing': "Establishing tunnel to {}...",
            'tunnel_established': "✓ Tunnel established: {} (Remote:{} ← Local:{})",
            'tunnel_failed': "✗ Failed to establish tunnel: {}",
            'tunnel_terminated': "✓ Tunnel terminated: {} (Remote:{} → Local:{})",
            'all_terminated': "All tunnels have been terminated",
            
            # Dialog Titles
            'select_config': "Select SSH Config File",
            'invalid_ports': "Invalid Port Configuration",
            'connection_error': "Connection Error",
            'no_selection': "No Selection",
            'confirm_termination': "Confirm Termination",
            'confirm_exit': "Confirm Exit",
            
            # Dialog Messages
            'ports_must_be_integers': "Port numbers must be valid integers.",
            'please_select_tunnel': "Please select a tunnel from the list to terminate.",
            'no_tunnels_to_terminate': "There are no active tunnels to terminate.",
            'terminate_all_confirm': "Are you sure you want to terminate all active tunnels?",
            'exit_with_tunnels': "You have active tunnels. Do you want to:\n\n• Exit and terminate all tunnels\n• Hide to system tray\n• Cancel and stay in application",
            'exit_confirm': "Are you sure you want to exit?",
            
            # Notifications
            'tunnel_established_title': "Tunnel Established",
            'tunnel_terminated_title': "Tunnel Terminated",
            'cleanup_complete': "Cleanup Complete",
            'running_background': "Running in Background",
            'minimized_to_tray': "Application minimized to system tray",
            
            # Tooltips
            'host_combo_tt': "Select configured SSH host from your config file",
            'remote_port_tt': "Port on the remote server",
            'local_port_tt': "Port on your local machine",
            'start_button_tt': "Establish SSH reverse tunnel",
            'tunnel_list_tt': "Active SSH tunnels - select one to manage",
            
            # System Tray
            'tray_tooltip': "SSH Tunnel Manager - {} active tunnel(s)",
            'tray_tunnels': "Active Tunnels: {}",
            'tray_exit': "Exit & Close All Tunnels"
        }
    
    def _spanish_strings(self):
        return {
            # Window and Application
            'app_title': "Administrador de Túneles SSH",
            'quit': "Salir",
            'show_window': "Mostrar Ventana",
            
            # SSH Configuration Group
            'ssh_config': "Configuración SSH",
            'config_file': "Archivo Config:",
            'browse': "Examinar...",
            
            # Tunnel Configuration Group
            'tunnel_config': "Configuración de Túnel",
            'ssh_host': "Host SSH:",
            'remote_port': "Puerto Remoto:",
            'local_port': "Puerto Local:",
            'start_tunnel': "Iniciar Túnel",
            'no_hosts': "No se encontraron hosts en el archivo config",
            'no_hosts_available': "No Hay Hosts Disponibles",
            
            # Active Tunnels Group
            'active_tunnels': "Túneles Activos",
            'no_active_tunnels': "No hay túneles activos",
            'active_tunnels_count': "Túneles activos: {}",
            'stop_selected': "Detener Túnel Seleccionado",
            'stop_all': "Detener Todos los Túneles",
            
            # Status Messages
            'ready': "Listo - Cargados {} hosts SSH",
            'config_updated': "Configuración actualizada - Cargados {} hosts SSH",
            'establishing': "Estableciendo túnel a {}...",
            'tunnel_established': "✓ Túnel establecido: {} (Remoto:{} ← Local:{})",
            'tunnel_failed': "✗ Error al establecer túnel: {}",
            'tunnel_terminated': "✓ Túnel terminado: {} (Remoto:{} → Local:{})",
            'all_terminated': "Todos los túneles han sido terminados",
            
            # Dialog Titles
            'select_config': "Seleccionar Archivo Config SSH",
            'invalid_ports': "Configuración de Puertos Inválida",
            'connection_error': "Error de Conexión",
            'no_selection': "Sin Selección",
            'confirm_termination': "Confirmar Terminación",
            'confirm_exit': "Confirmar Salida",
            
            # Dialog Messages
            'ports_must_be_integers': "Los números de puerto deben ser enteros válidos.",
            'please_select_tunnel': "Por favor, seleccione un túnel de la lista para terminar.",
            'no_tunnels_to_terminate': "No hay túneles activos para terminar.",
            'terminate_all_confirm': "¿Está seguro de que desea terminar todos los túneles activos?",
            'exit_with_tunnels': "Tiene túneles activos. ¿Desea:\n\n• Salir y terminar todos los túneles\n• Ocultar en la bandeja del sistema\n• Cancelar y permanecer en la aplicación",
            'exit_confirm': "¿Está seguro de que desea salir?",
            
            # Notifications
            'tunnel_established_title': "Túnel Establecido",
            'tunnel_terminated_title': "Túnel Terminado",
            'cleanup_complete': "Limpieza Completada",
            'running_background': "Ejecutándose en Segundo Plano",
            'minimized_to_tray': "Aplicación minimizada a la bandeja del sistema",
            
            # Tooltips
            'host_combo_tt': "Seleccionar host SSH configurado de su archivo config",
            'remote_port_tt': "Puerto en el servidor remoto",
            'local_port_tt': "Puerto en su máquina local",
            'start_button_tt': "Establecer túnel SSH inverso",
            'tunnel_list_tt': "Túneles SSH activos - seleccione uno para gestionar",
            
            # System Tray
            'tray_tooltip': "Administrador SSH - {} túnel(es) activo(s)",
            'tray_tunnels': "Túneles Activos: {}",
            'tray_exit': "Salir y Cerrar Todos los Túneles"
        }
    
    def get_text(self, key, *format_args):
        text = self.languages[self.current_lang].get(key, key)
        if format_args:
            return text.format(*format_args)
        return text
    
    def set_language(self, lang_code):
        if lang_code in self.languages:
            self.current_lang = lang_code
            return True
        return False

# --- [ 1. Lógica de Configuración y Gestión SSH ] ---

def get_default_config_path():
    """Retorna la ruta por defecto del archivo SSH config."""
    home_dir = os.path.expanduser("~")
    return os.path.join(home_dir, '.ssh', 'config')

def load_ssh_config(config_path):
    """Carga y parsea el archivo de configuración SSH."""
    config = paramiko.SSHConfig()
    hosts = []
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config.parse(f)
            
            for entry in config._config:
                if 'host' in entry and entry['host'] not in ('*',):
                    host_entry = entry['host']
                    if isinstance(host_entry, list):
                        hosts.extend(host_entry)
                    else:
                        hosts.extend(host_entry.split())

        except Exception as e:
            print(f"Error reading SSH configuration: {e}")
            return config, []
    
    hosts = sorted(list(set(hosts)))
    return config, hosts

class TunnelManager:
    def __init__(self):
        self.active_tunnels = {}
        self.lock = threading.Lock()

    def _generate_tunnel_id(self, alias, remote_port, local_port):
        """Genera un identificador único para el túnel."""
        return f"{alias}:{remote_port}:{local_port}"

    def start_tunnel(self, alias, remote_port, local_port):
        """Inicia un nuevo túnel SSH en segundo plano."""
        tunnel_id = self._generate_tunnel_id(alias, remote_port, local_port)
        
        with self.lock:
            if tunnel_id in self.active_tunnels:
                return False, f"Tunnel for {alias} (Remote:{remote_port} → Local:{local_port}) is already active."

            command = [
                'ssh', 
                '-R', f'{remote_port}:localhost:{local_port}', 
                alias, 
                '-N', 
                '-f'
            ]

            try:
                process = subprocess.Popen(
                    command, 
                    shell=False,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )
                
                time.sleep(2)
                
                if process.poll() is None:
                    pid = process.pid
                    success = True
                    message = f"Tunnel established: {alias} (Remote:{remote_port} ← Local:{local_port})"
                else:
                    stdout, stderr = process.communicate()
                    error_msg = stderr.decode().strip()
                    pid = None
                    success = False
                    message = f"Failed to establish tunnel: {error_msg if error_msg else 'Unknown error'}"
                
                if success and pid:
                    self.active_tunnels[tunnel_id] = {
                        'alias': alias, 
                        'remote_port': remote_port, 
                        'local_port': local_port,
                        'process_pid': pid
                    }
                
                return success, message
                
            except FileNotFoundError:
                return False, "Error: SSH client not found in system PATH."
            except Exception as e:
                return False, f"Connection error: {str(e)}"

    def _find_ssh_process_by_ports(self, local_port, remote_port, alias):
        """Encuentra procesos SSH por puertos y alias."""
        try:
            for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
                try:
                    if proc.info['name'] and 'ssh' in proc.info['name'].lower():
                        cmdline = proc.info['cmdline']
                        if cmdline and f"-R {remote_port}:localhost:{local_port}" in ' '.join(cmdline) and alias in ' '.join(cmdline):
                            return proc.info['pid']
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            return None
        except Exception:
            return None

    def stop_tunnel(self, tunnel_id):
        """Detiene un túnel activo."""
        with self.lock:
            if tunnel_id not in self.active_tunnels:
                return False, "Tunnel identifier not found."

            info = self.active_tunnels[tunnel_id]
            local_port = info['local_port']
            remote_port = info['remote_port']
            alias = info['alias']
            pid = info.get('process_pid')
            
            killed = False
            
            # Intentar matar por PID
            if pid:
                try:
                    process = psutil.Process(pid)
                    process.terminate()
                    try:
                        process.wait(timeout=3)
                    except psutil.TimeoutExpired:
                        process.kill()
                        process.wait()
                    killed = True
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            # Búsqueda alternativa por puertos
            if not killed:
                found_pid = self._find_ssh_process_by_ports(local_port, remote_port, alias)
                if found_pid:
                    try:
                        process = psutil.Process(found_pid)
                        process.terminate()
                        try:
                            process.wait(timeout=3)
                        except psutil.TimeoutExpired:
                            process.kill()
                            process.wait()
                        killed = True
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
            
            del self.active_tunnels[tunnel_id]
            
            if killed:
                return True, f"Tunnel terminated: {alias} (Remote:{remote_port} → Local:{local_port})"
            else:
                return False, f"Warning: Could not terminate process for {alias}. Tunnel removed from active list."

    def get_tunnel_list(self):
        """Retorna lista de túneles activos."""
        with self.lock:
            return [
                (tid, info['alias'], info['remote_port'], info['local_port']) 
                for tid, info in self.active_tunnels.items()
            ]

    def cleanup_tunnels(self):
        """Detiene todos los túneles activos."""
        print("Terminating all active tunnels...")
        tunnel_ids = list(self.active_tunnels.keys())
        
        for tunnel_id in tunnel_ids:
            success, message = self.stop_tunnel(tunnel_id)
            status = "✓" if success else "⚠"
            print(f"{status} {message}")
        
        print("Cleanup completed.")

# --- [ 2. Interfaz Gráfica con Soporte Multidioma ] ---

class TunnelApp(QMainWindow):
    def __init__(self, tunnel_manager):
        super().__init__()
        self.tunnel_manager = tunnel_manager
        self.translator = Translator()
        self.ssh_config = None
        self.hosts = []
        
        # Configuración inicial
        self.config_path = get_default_config_path()
        self._load_config_and_hosts()

        self._create_widgets()
        self._create_tray_icon()
        
        # Aplicar traducciones iniciales
        self.retranslate_ui()
        
        # Mostrar en primer plano al iniciar
        self.show()
        self.raise_()
        self.activateWindow()
        
        # Temporizador para actualizaciones
        self.update_timer = QTimer(self)
        self.update_timer.timeout.connect(self.update_gui_status)
        self.update_timer.start(2000)

    def _get_native_stylesheet(self):
        """Retorna un CSS mínimo que respeta el estilo nativo de Windows."""
        return """
            /* Estilos mínimos para mejorar legibilidad sin alterar el tema nativo */
            QGroupBox {
                font-weight: bold;
                margin-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                padding: 0 5px 0 5px;
            }
            QLabel#statusLabel {
                background-color: #f0f0f0;
                border: 1px solid #ccc;
                padding: 8px;
                border-radius: 3px;
            }
            QListWidget::item:selected {
                background-color: #0078d4;
                color: white;
            }
            QPushButton:disabled {
                color: #999;
            }
        """

    def _load_config_and_hosts(self):
        """Carga la configuración SSH y actualiza la lista de hosts."""
        self.ssh_config, self.hosts = load_ssh_config(self.config_path)

    def _create_widgets(self):
        """Crea los widgets de la interfaz con diseño nativo de Windows."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(12, 12, 12, 12)

        # Barra de idioma
        language_layout = QHBoxLayout()
        language_layout.addWidget(QLabel("Language / Idioma:"))
        
        self.language_combo = QComboBox()
        self.language_combo.addItem("English", 'en')
        self.language_combo.addItem("Español", 'es')
        self.language_combo.currentIndexChanged.connect(self.change_language)
        language_layout.addWidget(self.language_combo)
        
        language_layout.addStretch()
        main_layout.addLayout(language_layout)

        # Título de la aplicación
        self.title_label = QLabel()
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        self.title_label.setFont(title_font)
        main_layout.addWidget(self.title_label)

        # Línea separadora
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setFrameShadow(QFrame.Shadow.Sunken)
        main_layout.addWidget(separator)

        # Grupo de Configuración SSH
        self.config_group = QGroupBox()
        config_layout = QHBoxLayout(self.config_group)
        
        config_layout.addWidget(QLabel())
        self.config_path_label = QLineEdit(self.config_path)
        self.config_path_label.setReadOnly(True)
        self.config_path_label.setMinimumWidth(300)
        config_layout.addWidget(self.config_path_label)
        
        self.select_config_button = QPushButton()
        self.select_config_button.setFixedWidth(80)
        self.select_config_button.clicked.connect(self.select_config_file)
        config_layout.addWidget(self.select_config_button)
        
        main_layout.addWidget(self.config_group)

        # Grupo de Configuración de Túnel
        self.tunnel_group = QGroupBox()
        tunnel_layout = QVBoxLayout(self.tunnel_group)
        
        # Primera fila: Host SSH
        host_layout = QHBoxLayout()
        host_layout.addWidget(QLabel())
        self.host_combo = QComboBox()
        host_layout.addWidget(self.host_combo)
        tunnel_layout.addLayout(host_layout)
        
        # Segunda fila: Puertos
        ports_layout = QHBoxLayout()
        ports_layout.addWidget(QLabel())
        self.remote_port_input = QLineEdit("25565")
        self.remote_port_input.setFixedWidth(80)
        ports_layout.addWidget(self.remote_port_input)
        
        ports_layout.addWidget(QLabel())
        self.local_port_input = QLineEdit("25565")
        self.local_port_input.setFixedWidth(80)
        ports_layout.addWidget(self.local_port_input)
        
        ports_layout.addStretch()
        
        self.start_button = QPushButton()
        self.start_button.clicked.connect(self.start_tunnel_action)
        self.start_button.setFixedWidth(120)
        ports_layout.addWidget(self.start_button)
        
        tunnel_layout.addLayout(ports_layout)
        main_layout.addWidget(self.tunnel_group)

        # Grupo de Túneles Activos
        self.active_group = QGroupBox()
        active_layout = QVBoxLayout(self.active_group)
        
        # Contador de túneles
        self.tunnels_count_label = QLabel()
        self.tunnels_count_label.setStyleSheet("color: #666; font-size: 11px;")
        active_layout.addWidget(self.tunnels_count_label)
        
        self.tunnels_list_widget = QListWidget()
        self.tunnels_list_widget.setMinimumHeight(150)
        active_layout.addWidget(self.tunnels_list_widget)
        
        # Botones de control
        button_layout = QHBoxLayout()
        self.stop_selected_button = QPushButton()
        self.stop_selected_button.clicked.connect(self.stop_tunnel_action)
        self.stop_selected_button.setEnabled(False)
        
        self.stop_all_button = QPushButton()
        self.stop_all_button.clicked.connect(self.stop_all_tunnels_action)
        self.stop_all_button.setEnabled(False)
        
        button_layout.addWidget(self.stop_selected_button)
        button_layout.addWidget(self.stop_all_button)
        button_layout.addStretch()
        
        active_layout.addLayout(button_layout)
        main_layout.addWidget(self.active_group)

        # Barra de estado
        status_layout = QHBoxLayout()
        self.status_label = QLabel()
        self.status_label.setObjectName("statusLabel")
        self.status_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        status_layout.addWidget(self.status_label)
        
        main_layout.addLayout(status_layout)

        # Espacio flexible al final
        main_layout.addStretch()

        # Actualizar combo de hosts
        self._update_host_combo()

        # Conectar señales
        self.tunnels_list_widget.currentRowChanged.connect(
            lambda index: self.stop_selected_button.setEnabled(index != -1)
        )

    def retranslate_ui(self):
        """Actualiza todos los textos de la interfaz según el idioma actual."""
        # Window title
        self.setWindowTitle(self.translator.get_text('app_title'))
        
        # Title label
        self.title_label.setText(self.translator.get_text('app_title'))
        
        # SSH Configuration group
        self.config_group.setTitle(self.translator.get_text('ssh_config'))
        self.config_group.findChild(QLabel).setText(self.translator.get_text('config_file'))
        self.select_config_button.setText(self.translator.get_text('browse'))
        
        # Tunnel Configuration group
        self.tunnel_group.setTitle(self.translator.get_text('tunnel_config'))
        self.tunnel_group.findChildren(QLabel)[0].setText(self.translator.get_text('ssh_host'))
        self.tunnel_group.findChildren(QLabel)[1].setText(self.translator.get_text('remote_port'))
        self.tunnel_group.findChildren(QLabel)[2].setText(self.translator.get_text('local_port'))
        self.start_button.setText(self.translator.get_text('start_tunnel'))
        
        # Active Tunnels group
        self.active_group.setTitle(self.translator.get_text('active_tunnels'))
        self.stop_selected_button.setText(self.translator.get_text('stop_selected'))
        self.stop_all_button.setText(self.translator.get_text('stop_all'))
        
        # Tooltips
        self.host_combo.setToolTip(self.translator.get_text('host_combo_tt'))
        self.remote_port_input.setToolTip(self.translator.get_text('remote_port_tt'))
        self.local_port_input.setToolTip(self.translator.get_text('local_port_tt'))
        self.start_button.setToolTip(self.translator.get_text('start_button_tt'))
        self.tunnels_list_widget.setToolTip(self.translator.get_text('tunnel_list_tt'))
        
        # Status
        self.status_label.setText(self.translator.get_text('ready', len(self.hosts)))
        
        # Update tunnels count
        self.update_tunnels_count_label()
        
        # Update tray menu
        self.update_tray_menu()

    def change_language(self):
        """Cambia el idioma de la aplicación."""
        lang_code = self.language_combo.currentData()
        if self.translator.set_language(lang_code):
            self.retranslate_ui()

    def update_tunnels_count_label(self):
        """Actualiza la etiqueta de conteo de túneles."""
        tunnel_count = len(self.tunnel_manager.active_tunnels)
        if tunnel_count > 0:
            self.tunnels_count_label.setText(
                self.translator.get_text('active_tunnels_count', tunnel_count)
            )
        else:
            self.tunnels_count_label.setText(
                self.translator.get_text('no_active_tunnels')
            )

    def update_tray_menu(self):
        """Actualiza el menú de la bandeja del sistema."""
        if hasattr(self, 'tray_icon'):
            # Recrear el menú con los nuevos textos
            tray_menu = QMenu()
            
            show_action = tray_menu.addAction(self.translator.get_text('show_window'))
            show_action.triggered.connect(self.show_normal)
            
            count = len(self.tunnel_manager.active_tunnels)
            self.tunnels_count_action = tray_menu.addAction(
                self.translator.get_text('tray_tunnels', count)
            )
            self.tunnels_count_action.setEnabled(False)
            
            tray_menu.addSeparator()
            
            quit_action = tray_menu.addAction(self.translator.get_text('tray_exit'))
            quit_action.triggered.connect(self.handle_quit_action)
            
            self.tray_icon.setContextMenu(tray_menu)

    def select_config_file(self):
        """Abre diálogo para seleccionar archivo de configuración SSH."""
        file_name, _ = QFileDialog.getOpenFileName(
            self, 
            self.translator.get_text('select_config'),
            os.path.expanduser("~/.ssh/"), 
            "SSH Config Files (config);;All Files (*)"
        )
        if file_name:
            self.config_path = file_name
            self.config_path_label.setText(self.config_path)
            self._load_config_and_hosts()
            self._update_host_combo()
            self.status_label.setText(
                self.translator.get_text('config_updated', len(self.hosts))
            )

    def _update_host_combo(self):
        """Actualiza el combobox con los hosts disponibles."""
        self.host_combo.clear()
        if self.hosts:
            self.host_combo.addItems(self.hosts)
            self.start_button.setEnabled(True)
            self.start_button.setText(self.translator.get_text('start_tunnel'))
        else:
            self.host_combo.addItem(self.translator.get_text('no_hosts'))
            self.start_button.setEnabled(False)
            self.start_button.setText(self.translator.get_text('no_hosts_available'))

    def _create_tray_icon(self):
        """Crea el icono de la bandeja del sistema."""
        icon_path = resource_path("icon.ico")
        
        if os.path.exists(icon_path):
            icon = QIcon(icon_path)
        else:
            # Fallback a ícono del sistema más apropiado
            icon = QApplication.style().standardIcon(
                QApplication.style().StandardPixmap.SP_ComputerIcon
            )
        
        self.tray_icon = QSystemTrayIcon(icon, self)
        self.tray_icon.activated.connect(self.tray_icon_activated)
        
        # El menú se creará en update_tray_menu()
        self.update_tray_menu()
        
        self.tray_icon.show()
        self.update_tray_icon_tooltip()

    def handle_quit_action(self):
        """Maneja la acción de salir desde la bandeja."""
        self.cleanup_and_quit()

    def cleanup_and_quit(self):
        """Limpia recursos y cierra la aplicación."""
        self.tunnel_manager.cleanup_tunnels()
        QApplication.quit()

    def tray_icon_activated(self, reason):
        """Maneja las interacciones con el icono de la bandeja."""
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            if self.isVisible():
                self.hide()
            else:
                self.show_normal()

    def show_normal(self):
        """Muestra y activa la ventana principal."""
        self.show()
        self.raise_()
        self.activateWindow()

    def update_gui_status(self):
        """Actualiza el estado de la interfaz."""
        self.update_active_tunnels_list()
        self.update_tray_icon_tooltip()
        self.update_tunnels_count_label()

    def update_tray_icon_tooltip(self):
        """Actualiza el tooltip del icono de bandeja."""
        count = len(self.tunnel_manager.active_tunnels)
        tooltip = self.translator.get_text('tray_tooltip', count)
        self.tray_icon.setToolTip(tooltip)
        
        # Actualizar también el texto del menú de la bandeja
        if hasattr(self, 'tunnels_count_action'):
            self.tunnels_count_action.setText(
                self.translator.get_text('tray_tunnels', count)
            )

    def start_tunnel_action(self):
        """Inicia un nuevo túnel SSH."""
        alias = self.host_combo.currentText()
        remote_port = self.remote_port_input.text()
        local_port = self.local_port_input.text()
        
        if not (remote_port.isdigit() and local_port.isdigit()):
            QMessageBox.critical(
                self, 
                self.translator.get_text('invalid_ports'),
                self.translator.get_text('ports_must_be_integers')
            )
            return

        r_port = int(remote_port)
        l_port = int(local_port)
        
        self.status_label.setText(self.translator.get_text('establishing', alias))
        self.start_button.setEnabled(False)
        QApplication.processEvents()
        
        success, message = self.tunnel_manager.start_tunnel(alias, r_port, l_port)
        
        self.start_button.setEnabled(True)
        
        if success:
            self.status_label.setText("✓ " + message)
            self.tray_icon.showMessage(
                self.translator.get_text('tunnel_established_title'),
                message, 
                QSystemTrayIcon.MessageIcon.Information, 
                3000
            )
        else:
            self.status_label.setText("✗ " + message)
            QMessageBox.critical(
                self,
                self.translator.get_text('connection_error'),
                message
            )

    def stop_tunnel_action(self):
        """Detiene el túnel seleccionado."""
        selected_item = self.tunnels_list_widget.currentItem()
        
        if selected_item:
            tunnel_id = selected_item.data(Qt.ItemDataRole.UserRole)
            success, message = self.tunnel_manager.stop_tunnel(tunnel_id)
            
            if success:
                self.status_label.setText("✓ " + message)
                self.tray_icon.showMessage(
                    self.translator.get_text('tunnel_terminated_title'),
                    message, 
                    QSystemTrayIcon.MessageIcon.Information, 
                    3000
                )
            else:
                self.status_label.setText("⚠ " + message)
        else:
            QMessageBox.warning(
                self, 
                self.translator.get_text('no_selection'),
                self.translator.get_text('please_select_tunnel')
            )

    def stop_all_tunnels_action(self):
        """Detiene todos los túneles activos."""
        if not self.tunnel_manager.active_tunnels:
            QMessageBox.information(
                self,
                self.translator.get_text('no_selection'),
                self.translator.get_text('no_tunnels_to_terminate')
            )
            return
            
        reply = QMessageBox.question(
            self,
            self.translator.get_text('confirm_termination'),
            self.translator.get_text('terminate_all_confirm'),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.tunnel_manager.cleanup_tunnels()
            self.status_label.setText(self.translator.get_text('all_terminated'))
            self.tray_icon.showMessage(
                self.translator.get_text('cleanup_complete'),
                self.translator.get_text('all_terminated'),
                QSystemTrayIcon.MessageIcon.Information,
                3000
            )

    def update_active_tunnels_list(self):
        """Actualiza la lista de túneles activos."""
        tunnels = self.tunnel_manager.get_tunnel_list()
        
        # Actualizar contador
        tunnel_count = len(tunnels)
        self.stop_all_button.setEnabled(tunnel_count > 0)
        
        # Reconstruir lista si hay cambios
        current_count = self.tunnels_list_widget.count()
        if current_count != tunnel_count:
            self.tunnels_list_widget.clear()
            
            for tid, alias, r_port, l_port in tunnels:
                item_text = f"{alias} - Remote:{r_port} → Local:{l_port}"
                item = QListWidgetItem(item_text)
                item.setData(Qt.ItemDataRole.UserRole, tid)
                
                # Usar ícono nativo de Windows para indicar estado activo
                item.setIcon(QApplication.style().standardIcon(
                    QApplication.style().StandardPixmap.SP_DialogApplyButton
                ))
                
                self.tunnels_list_widget.addItem(item)

    def closeEvent(self, event):
        """Maneja el evento de cierre de la ventana."""
        if self.tunnel_manager.active_tunnels:
            reply = QMessageBox.question(
                self, 
                self.translator.get_text('confirm_exit'),
                self.translator.get_text('exit_with_tunnels'),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No | QMessageBox.StandardButton.Cancel,
                QMessageBox.StandardButton.Cancel
            )

            if reply == QMessageBox.StandardButton.Yes:
                self.cleanup_and_quit()
                event.accept()
            elif reply == QMessageBox.StandardButton.No:
                self.hide()
                self.tray_icon.showMessage(
                    self.translator.get_text('running_background'),
                    self.translator.get_text('minimized_to_tray'),
                    QSystemTrayIcon.MessageIcon.Information,
                    2000
                )
                event.ignore()
            else:
                event.ignore()
        else:
            reply = QMessageBox.question(
                self,
                self.translator.get_text('confirm_exit'),
                self.translator.get_text('exit_confirm'),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                self.cleanup_and_quit()
                event.accept()
            else:
                event.ignore()

# --- [ 3. Punto de Entrada ] ---

if __name__ == '__main__':
    try:
        import psutil
    except ImportError:
        print("Error: Required package 'psutil' not installed.")
        print("Please install it using: pip install psutil")
        sys.exit(1)
    
    # Inicializar aplicación
    manager = TunnelManager()
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setApplicationName("SSH Tunnel Manager")
    app.setApplicationVersion("1.0")
    
    # Establecer ícono de la aplicación
    icon_path = resource_path("icon.ico")
    if os.path.exists(icon_path):
        app_icon = QIcon(icon_path)
        app.setWindowIcon(app_icon)

    window = TunnelApp(manager)
    
    try:
        sys.exit(app.exec())
    except Exception as e:
        print(f"Application error: {e}")
    finally:
        manager.cleanup_tunnels()