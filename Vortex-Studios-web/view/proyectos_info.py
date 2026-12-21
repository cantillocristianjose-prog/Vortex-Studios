import reflex as rx
import styles.styles as styles
from styles.styles import Size,Spacing
from styles.colors import TextColor, Color


def proyectos_info() -> rx.Component:
        return rx.grid(
            rx.vstack(
                rx.text("02 / En desarrollo",
                        align="left",
                        style=styles.text_red_style),
                rx.text("Un mundo al borde del final.",
                        style=styles.title_style),
                rx.image(src="/images/poster_conceptual_desarrollo.png"),
            ),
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
