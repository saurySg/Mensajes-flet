import flet as ft


def mostrar_error(page: ft.Page, mensaje: str):
    """Muestra un diálogo de error con un mensaje descriptivo."""

    def cerrar_dialogo(e):
        dialogo.open = False
        page.update()

    dialogo = ft.AlertDialog(
        modal=True,
        title=ft.Row(
            [
                ft.Icon(ft.Icons.ERROR_OUTLINE, color=ft.Colors.RED_700, size=28),
                ft.Text("Error", weight=ft.FontWeight.BOLD, color=ft.Colors.RED_700),
            ]
        ),
        content=ft.Text(mensaje, size=16),
        actions=[
            ft.TextButton("Aceptar", on_click=cerrar_dialogo),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )

    page.overlay.append(dialogo)
    dialogo.open = True
    page.update()
