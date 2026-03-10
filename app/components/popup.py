import flet as ft


def mostrar_popup(page: ft.Page, titulo: str, mensaje: str):
    """Muestra un diálogo emergente (popup) con un título y un mensaje."""

    def cerrar_dialogo(e):
        dialogo.open = False
        page.update()

    dialogo = ft.AlertDialog(
        modal=True,
        title=ft.Text(titulo, weight=ft.FontWeight.BOLD),
        content=ft.Text(mensaje, size=16),
        actions=[
            ft.TextButton("Cerrar", on_click=cerrar_dialogo),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )

    page.overlay.append(dialogo)
    dialogo.open = True
    page.update()
