import reflex as rx
import styles.styles as styles
from components.navbar import navbar
from styles.styles import Size,Spacing
from components.footer import footer
from styles.colors import TextColor, Color
from routers import Route
from view.participa_info import participa_info
from state.PageState import PageState
import view.utils as utils

@rx.page(
    route=Route.PARTICIPA.value,
    title=utils.participa_title,
    description=utils.participa_descripcion,
    image=utils.preview,
    meta=utils.participa_meta,
    on_load=PageState.cargar
)

def participa() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            participa_info(),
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