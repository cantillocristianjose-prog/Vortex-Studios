import reflex as rx
import styles.styles as styles
from styles.styles import Size,Spacing
from styles.colors import TextColor, Color
from components.link_button import link_button
from components.loading_overlay import loading_overlay
from state.PageState import PageState


def proyectos_info() -> rx.Component:
        return rx.grid(
             loading_overlay(
                rx.vstack(
                        rx.text("02 / En desarrollo",
                                align="left",
                                style=styles.text_red_style),
                        rx.text("Un mundo al borde del final.",
                                style=styles.title_style),
                        rx.image(src="/images/poster_conceptual_desarrollo.png"),
                ),
                loading=PageState.loading,
                width="100%"
             ),
             loading_overlay(
                     
                rx.vstack(
                        rx.text("Proyecto cinematográfico",
                                style=styles.text_red_style,
                                align="center"),
                        rx.text("EL APOCALIPSIS: PROTOCOLO CERO",
                                style=styles.subtitle_style),
                        rx.text("""
                                En medio de un apocalipsis zombi, 
                                Daniel Rojas emprende una desesperada búsqueda de su hermano 
                                mientras intenta sobrevivir a una ciudad devastada. 
                                Entre personas desconocidas, pérdidas y secretos relacionados 
                                con HELIX INDUSTRIES, descubrirá que sobrevivir puede ser mucho 
                                más difícil que mantenerse con vida. EL APOCALIPSIS: PROTOCOLO CERO 
                                es un largometraje independiente de terror, supervivencia y drama, 
                                actualmente en desarrollo por VORTEX STUDIOS.
                                """,
                                color=TextColor.BODY.value),
                        rx.flex(
                        rx.card("Terror"), 
                        rx.card("Supervivencia"),
                        rx.card("Drama"),
                        rx.card("Producción independiente"),
                        spacing=Spacing.SMALL.value      
                        ),
                        link_button("Solicitar información",
                                "mailto:vortexstudioslatam@gmail.com?subject=Informaci%C3%B3n%20sobre%20EL%20APOCALIPSIS",
                        ),
                        align="start",
                        justify="start",
                ),
                loading=PageState.loading,
                width="100%"
             ),
            columns={"initial": "1", "sm": "2fr 3fr"}, 
            align="center",
            justify="between",
            spacing=Spacing.SMALL.value,
            width="100%",                               
        )
