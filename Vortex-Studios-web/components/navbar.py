import reflex as rx
import styles.styles as styles
from styles.colors import Color as Color
from styles.colors import TextColor as TextColor
from styles.styles import Size,Spacing
from routers import Route

def navbar() -> rx.Component:
    return rx.hstack(
        rx.link(

            rx.image(src="/images/Vortex_Studio.png",
                    alt="Vortex Studios image",
                    width="150px",height="35px"),
            href=Route.INDEX.value
        ),
        rx.grid(
            rx.link(
                rx.button(
                    rx.text("Inicio",color=TextColor.HEADER.value),
                    color=Color.PRIMARY.value,
                    
                ),
                href=Route.INDEX.value
            ),
            rx.link(
                rx.button(
                    rx.text("Proyectos",color=TextColor.HEADER.value),
                    color=Color.PRIMARY.value,href=Route.PROYECTOS.value
                ),
                href=Route.PROYECTOS.value
            ),

            rx.link(
                rx.button(
                    rx.text("Participa",color=TextColor.HEADER.value),
                    color=Color.PRIMARY.value,href=Route.PARTICIPA.value
                ),
                href=Route.PARTICIPA.value
            ),

            rx.link(
                rx.button(
                    rx.text("Contacto",color=TextColor.HEADER.value),
                    color=Color.PRIMARY.value,href=Route.CONTACTO.value
                ),
                href=Route.CONTACTO.value
            ),
            spacing=Spacing.ZERO.value,
            columns={"initial": "2", "sm": "4"},
        ),
        rx.spacer(),
        position="sticky",
        bg=Color.PRIMARY.value,
        justify="between",
        align="center",
        padding_x=Size.BIG.value,
        padding_y=Size.DEFAULT.value,
        z_index="999",
        width="100%",
        top="0",
        spacing=Spacing.BIG.value
    )