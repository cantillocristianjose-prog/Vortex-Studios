import reflex as rx
import styles.styles as styles
from styles.styles import Size,Spacing
from styles.colors import TextColor, Color
from components.crards import cards
from components.loading_overlay import loading_overlay
from state.PageState import PageState

def participa_info() -> rx.Component:
    return rx.grid(
        loading_overlay(
            rx.text("03 / Forma parte",style=styles.text_red_style),
            rx.text("Tu talento puede ser parte de esto.", style=styles.title_style,padding_y="10px"),
            rx.grid(
                cards("01 / ELENCO", 
                    "Actores y extras",
                    """
                    Personas interesadas en interpretar personajes, figuración y participar 
                    frente a cámara.
                    """),
                cards("02 / PRODUCCIÓN",
                    "Equipo técnico",
                    "Apoyo en cámara, sonido, iluminación, producción, arte, maquillaje y detrás de cámaras."
                ),
                cards("03 / DIGITAL",
                    "Artistas 3D y edición",
                    "Personas con interés en Blender, efectos visuales, montaje, diseño y creación de ambientes."
                ),
                columns={"initial": "1", "md": "3"},   # móvil: 1 columna, PC: 3
                spacing=Spacing.SMALL.value,
                width="100%",
            ),
            loading=PageState.loading,
            width="100%"
        ),
        loading_overlay(
            rx.box(
                rx.text(
                    rx.text.strong("Transparencia: "),
                    """
                    la participación en esta etapa se plantea como voluntaria y 
                    no remunerada. Las condiciones, 
                    funciones, tiempos y necesidades se informarán claramente antes 
                    de cualquier participación. Los menores de edad requieren las 
                    autorizaciones y condiciones legales aplicables.
                    """),
                width="100%",
                margin_y=Size.DEFAULT.value,
                padding="17px 19px",
                background="#F43030",
                border_radius="5px"
            ),
            loading=PageState.loading,
            width="100%"
        ),
        columns="1",          # una sola columna que ocupa todo el ancho
        spacing=Spacing.SMALL.value,
        width="100%",     
    )