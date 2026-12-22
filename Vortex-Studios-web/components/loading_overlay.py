import reflex as rx

KEYFRAMES = """
@keyframes vortex-spin {
  from { transform: rotate(0deg); }
  to   { transform: rotate(360deg); }
}
"""

def loading_overlay(
    *children,
    loading,
    logo: str = "/images/logotipo_de_carga.png",
    logo_size: str = "96px",
    overlay_bg: str = "#0d0d14",     # color sólido: pon el mismo fondo de tu web
    spin_seconds: int = 6,           # más alto = gira más lento
    **props,
) -> rx.Component:
    return rx.box(
        rx.el.style(KEYFRAMES),
        *children,
        rx.cond(
            loading,
            rx.center(
                rx.image(
                    src=logo,
                    alt="Cargando",
                    width=logo_size,
                    style={"animation": f"vortex-spin {spin_seconds}s linear infinite"},
                ),
                position="absolute",
                top="0",
                left="0",
                width="100%",
                height="100%",
                z_index="10",
                background=overlay_bg,   # opaco: ya no se ve lo de atrás
            ),
        ),
        position="relative",
        **props,
    )