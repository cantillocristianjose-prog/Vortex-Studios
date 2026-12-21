import reflex as rx
from styles.colors import Color, TextColor
from styles.styles import Size,Spacing

def index_info() -> rx.Component:
    return rx.grid(
        rx.vstack(
            rx.text("01 / Quienes somos", color=Color.PRIMARY.value),
            rx.text(
                "Crear. Contar. Dejar huella.",
                color=TextColor.HEADER.value,
                size=Spacing.VERY_BIG.value,
            ),
            rx.text(rx.text.strong("VORTEX STUDIOS", color=TextColor.HEADER.value),"""
            es una iniciativa de producción audiovisual independiente enfocada en 
            desarrollar películas y contenidos originales. Apostamos por contar historias intensas,
            construir mundos y dar espacio al talento creativo.
            Nuestro objetivo es crecer proyecto a proyecto, reuniendo personas con ganas de aprender, 
            crear y aportar desde diferentes áreas de la producción.""",
            color=TextColor.BODY.value)
        ),
        rx.vstack(
            rx.text("""Un espacio independiente para desarrollar proyectos audiovisuales 
                    desde la pasión, el trabajo colaborativo y las ideas que merecen 
                    llegar a la pantalla.""",
                    align="center",
                    color=TextColor.BODY.value),
            rx.grid(
                rx.card(
                    rx.text("01",color=Color.PRIMARY.value, 
                            as_="span",
                            weight="bold",
                            size=Spacing.MEDIUM_BIG.value
                    ),
                    rx.text("Historias originales"),
                    padding=Size.BIG.value
                ),
                rx.card(
                    rx.text("02",color=Color.PRIMARY.value, 
                            as_="span",
                            weight="bold",
                            size=Spacing.MEDIUM_BIG.value
                    ),
                    rx.text("Trabajo colaborativo"),
                    padding=Size.BIG.value
                ),
                rx.card(
                    rx.text("03",color=Color.PRIMARY.value, 
                            as_="span",
                            weight="bold",
                            size=Spacing.MEDIUM_BIG.value
                    ),
                    rx.text("Visión cinematográfica"),
                    padding=Size.BIG.value
                ),
                rx.card(
                    rx.text("04",color=Color.PRIMARY.value,
                            as_="span",
                            weight="bold",
                            size=Spacing.MEDIUM_BIG.value
                    ),
                    rx.text("Talento emergente"),
                    padding=Size.BIG.value
                ),
                width="100%",
                spacing=Spacing.SMALL.value,
                columns={"initial": "1", "sm": "2"},
            )
        ),
        align="center",
        spacing=Spacing.BIG.value,
        width="100%",
        columns={"initial": "1", "sm": "2"},
    )