import reflex as rx

KEYFRAMES = """
@keyframes vortex-pulse {
  0%, 100% { transform: scale(1);   opacity: 0.6; }
  50%      { transform: scale(1.12); opacity: 1;   }
}
"""

def loading_overlay(
    *children,
    loading,                                   # variable booleana del State
    logo: str = "/images/logotipo_de_carga.png",
    logo_size: str = "96px",
    overlay_bg: str = "rgba(15, 15, 20, 0.7)",  # fondo semitransparente
    blur: str = "4px",
    **props,
) -> rx.Component:
    return rx.box(
        rx.el.style(KEYFRAMES),                 # define la animación
        *children,                              # tu contenido normal
        rx.cond(
            loading,
            rx.center(
                rx.image(
                    src=logo,
                    alt="Cargando",
                    width=logo_size,
                    style={"animation": "vortex-pulse 1.4s ease-in-out infinite"},
                ),
                position="absolute",
                top="0",
                left="0",
                width="100%",
                height="100%",
                z_index="10",
                background=overlay_bg,
                style={"backdrop_filter": f"blur({blur})"},
            ),
        ),
        position="relative",
        **props,
    )