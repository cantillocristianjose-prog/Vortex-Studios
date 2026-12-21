import reflex as rx
import styles.styles as styles
from components.navbar import navbar
from styles.styles import Size,Spacing
from view.index_info import index_info
from components.footer import footer

def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                index_info(),
                width="100%",
            ),
            max_width=styles.MAX_WIDTH,
            width="100%",
            margin_y=Size.BIG.value,
            margin_x="auto",
            padding=Size.BIG.value,
        ),
        footer()
    )