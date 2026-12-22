import reflex as rx
import styles.styles as styles
from components.navbar import navbar
from styles.styles import Size,Spacing
from view.contacto_info import contacto_info
from components.footer import footer
from styles.colors import TextColor, Color
from routers import Route
from state.PageState import PageState
import view.utils as utils

@rx.page(
    route=Route.CONTACTO.value,
    title=utils.contacto_title,
    description=utils.contacto_descripcion,
    image=utils.preview,
    meta=utils.contacto_meta,
    on_load=PageState.cargar
)

def contacto() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                contacto_info(),
                width="100%",
            ),
            max_width="1200px",
            width="100%",
            margin_y=Size.BIG.value,
            margin_x="auto",
            padding=Size.BIG.value,
        ),
        footer(),
        display="flex",
        flex_direction="column",
        min_height="100vh"
    )