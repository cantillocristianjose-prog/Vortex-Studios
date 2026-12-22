import reflex as rx
import styles.styles as styles
from components.navbar import navbar
from styles.styles import Size,Spacing
from view.index_info import index_info
from components.footer import footer
from styles.colors import TextColor, Color
from routers import Route
import view.utils as utils
from state.PageState import PageState

@rx.page(
    route=Route.INDEX.value,
    title=utils.index_title,
    description=utils.index_descripcion,
    image=utils.preview,
    meta=utils.index_meta,
    on_load=PageState.cargar
)

def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                index_info(),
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