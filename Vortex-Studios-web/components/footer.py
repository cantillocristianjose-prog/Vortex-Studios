import reflex as rx
import styles.styles as styles
from styles.colors import TextColor as TextColor
from styles.colors import Color as Color
from styles.styles import Size as Size
from styles.styles import Spacing as Spacing

def footer() -> rx.Component:
    return rx.vstack(
        rx.separator(size=Spacing.DEFAULT.value),
        rx.hstack(
            rx.image(src="/images/Vortex estudio texto normal.png",
                        alt="Vortex Studios texto normal", 
                        width="10%",
                        height="10%"
                    ),
            rx.spacer(),
            rx.text("© 2026 Vortex Studios. Todos los derechos reservados.", 
                    color=TextColor.BODY.value),
            rx.spacer(),
            rx.text("Historias que sobreviven.", 
                    color=TextColor.BODY.value),
            align="center",
            justify="center",
            padding_y=Size.MEDIUM.value,
            padding_x=Size.VERY_BIG.value
        ),
        align="center",
        justify="center",
        margin_top="auto",
        width="100%",
    )
            