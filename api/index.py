"""Entrada de TaskFlow en Vercel.

Vercel ejecuta este archivo como función de Python. La app real vive en backend/app/: aquí solo
se prepara el entorno (carpeta de trabajo y ruta de importación) y se importa.
"""
import os
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parent.parent / "backend"

# La app usa rutas relativas a backend/ (app/static, app/templates).
os.chdir(BACKEND)
sys.path.insert(0, str(BACKEND))

from app.main import app  # noqa: E402,F401
