import reflex as rx
import styles.styles as styles
from styles.colors import Color as Color
from styles.colors import TextColor as TextColor
from styles.styles import Size,Spacing
from routers import Route
from state.PageState import PageState
from components.snow import snow_overlay

def navbar() -> rx.Component:
    return rx.fragment(
        snow_overlay(PageState.snow),
        rx.hstack(
            rx.box(
                rx.image(src="/images/Vortex_Studios_FF.png",
                        alt="Vortex Studios image",
                        width="150px",height="35px"),
                on_click=PageState.toggle_snow,
            ),
            rx.flex(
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
                spacing=Spacing.MEDIUM_SMALL.value,
                wrap="wrap",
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
    )
