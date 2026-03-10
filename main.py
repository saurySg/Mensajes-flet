"""
Practica 5 - Mensajes
Punto de entrada principal de la aplicación.
Ejecuta: python main.py
"""
from app.mensajes import main
import flet as ft

if __name__ == "__main__":
    ft.app(target=main)
