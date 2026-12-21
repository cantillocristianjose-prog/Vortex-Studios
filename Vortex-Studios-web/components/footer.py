import reflex as rx
import styles.styles as styles
from styles.colors import TextColor as TextColor
from styles.styles import Size as Size

def footer() -> rx.Component:
    return rx.hstack(
        rx.image(src="/images/Vortex estudio texto normal.png",
                  alt="Vortex Studios texto normal", 
                  width="15%",
                  height="15%"
                ),
        rx.spacer(),
        rx.text("© 2026 Vortex Studios. Todos los derechos reservados.", 
                color=TextColor.BODY.value),
        rx.spacer(),
        rx.text("Historias que sobreviven.", color=TextColor.BODY.value),
        padding_y=Size.VERY_BIG.value,
        padding_x=Size.VERY_BIG.value,
        direction="row",
        align="center",
        justify="center",
        margin_top="auto",   # lo manda al fondo
        width="100%",
    )