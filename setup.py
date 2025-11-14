# setup.py
from cx_Freeze import setup, Executable
import sys

# Dependencias incluidas automáticamente
build_exe_options = {
    "packages": ["PySide6", "paramiko", "psutil"],
    "excludes": ["tkinter", "unittest", "email", "http", "urllib"],
    "include_files": [],
}

base = None
if sys.platform == "win32":
    base = "Win32GUI"  # Para aplicación sin consola

setup(
    name="SSH Tunnel Manager",
    version="1.0",
    description="Professional SSH Tunnel Management Tool",
    options={"build_exe": build_exe_options},
    executables=[
        Executable(
            "ssh_tunnel_manager.py",
            base=base,
            icon="icon.ico",  # Opcional: añade un icono
            target_name="SSHTunnelManager.exe"
        )
    ]
)