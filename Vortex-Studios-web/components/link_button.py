import reflex as rx
import styles.styles as styles
from styles.colors import Color,TextColor

def link_button(
    body: str,
    url: str,
    external: bool = True,
    border_radius: str = "0px",
    width: str = "100%",
    text_align: str = "center",
) -> rx.Component:
    return rx.link(
        rx.button(
            rx.text(body,style=styles.text_buttom),
            border_radius=border_radius,   # sobrescribe el del BASE_STYLE
            width="100%",
            text_align=text_align,
            justify_content=text_align,
        ),
        href=url,
        is_external=external,
        display="block",                   # para que el ancho funcione
        width=width,
    )
