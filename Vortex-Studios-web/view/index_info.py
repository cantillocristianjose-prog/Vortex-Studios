import reflex as rx
import styles.styles as styles
from styles.colors import Color, TextColor
from styles.styles import Size,Spacing
from styles.fonts import Font
from components.loading_overlay import loading_overlay
from state.PageState import PageState

def index_info() -> rx.Component:
    return rx.grid(
        loading_overlay(
            rx.vstack(
                rx.text("01 / Quienes somos",
                        style=styles.text_red_style),
                rx.text(
                    "Crear. Contar. Dejar huella.",
                    style=styles.title_style
                ),
                rx.text(rx.text.strong("VORTEX STUDIOS", color=TextColor.HEADER.value),"""
                es una iniciativa de producción audiovisual independiente enfocada en 
                desarrollar películas y contenidos originales. Apostamos por contar historias intensas,
                construir mundos y dar espacio al talento creativo.
                Nuestro objetivo es crecer proyecto a proyecto, reuniendo personas con ganas de aprender, 
                crear y aportar desde diferentes áreas de la producción.""",
                color=TextColor.BODY.value),
                rx.hstack(
                    rx.box(
                        width="4px",
                        align_self="stretch",
                        flex_shrink="0",
                        bg=Color.PRIMARY.value,
                        border_radius="2px",
                    ),
                    rx.text(
                        "No necesitas una gran industria para empezar a contar una gran historia.",
                        size=Spacing.MEDIUM_BIG.value,
                        color=TextColor.HEADER.value,
                    ),
                    align="stretch",
                    spacing="4",
                    margin_top="16px",
                ),
            ),
            loading=PageState.loading,
            width="100%"
        ),
        loading_overlay(
            rx.vstack(
                rx.text("""Un espacio independiente para desarrollar proyectos audiovisuales 
                        desde la pasión, el trabajo colaborativo y las ideas que merecen 
                        llegar a la pantalla.""",
                        align="center",
                        color=TextColor.BODY.value),
                rx.grid(
                    rx.card(
                        rx.text("01", color=Color.PRIMARY.value, as_="span", weight="bold", size=Spacing.MEDIUM_BIG.value),
                        rx.text("Historias originales"),
                        padding=Size.LARGE.value,
                        min_width="0",
                    ),
                    rx.card(
                        rx.text("02", color=Color.PRIMARY.value, as_="span", weight="bold", size=Spacing.MEDIUM_BIG.value),
                        rx.text("Trabajo colaborativo"),
                        padding=Size.LARGE.value,
                        min_width="0",
                    ),
                    rx.card(
                        rx.text("03", color=Color.PRIMARY.value, as_="span", weight="bold", size=Spacing.MEDIUM_BIG.value),
                        rx.text("Visión cinematográfica"),
                        padding=Size.LARGE.value,
                        min_width="0",
                    ),
                    rx.card(
                        rx.text("04", color=Color.PRIMARY.value, as_="span", weight="bold", size=Spacing.MEDIUM_BIG.value),
                        rx.text("Talento emergente"),
                        padding=Size.LARGE.value,
                        min_width="0",
                    ),
                    width="100%",
                    spacing=Spacing.SMALL.value,
                    columns={"initial": "1", "sm": "2"},
                )
            ),
            loading=PageState.loading
        ),
        columns={"initial": "1", "sm": "2"},
        align="center",
        justify="between",
        spacing=Spacing.BIG.value,
        width="100%",
    )