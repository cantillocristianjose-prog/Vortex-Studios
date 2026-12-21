import reflex as rx
import styles.styles as styles
from components.navbar import navbar
from styles.styles import Size,Spacing
from components.footer import footer
from styles.colors import TextColor, Color
from routers import Route
import view.utils as utils

@rx.page(
    route=Route.PROYECTOS.value,

)

def proyectos() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.grid(
                rx.image(src="/images/poster_conceptual_desarrollo.png"),
                rx.vstack(
                    rx.text("Proyecto cinematográfico",
                            align="center"),
                    rx.text("EL APOCALIPSIS: PROTOCOLO CERO",
                            weight="bold",Size="4")
                ),
                columns={"initial": "1", "sm": "2"},
                align="center",
                justify="between",
                spacing=Spacing.BIG.value,
                width="50%",
                padding_y= Size.VERY_BIG.value
            )
        ),
        footer(),
        display="flex",
        flex_direction="column",
        min_height="100vh"
    )