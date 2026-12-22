import random
import reflex as rx

KEYFRAMES = """
@keyframes vortex-snow-fall {
  0%   { transform: translate3d(0, -10vh, 0); }
  100% { transform: translate3d(30px, 110vh, 0); }
}
"""

def _flakes(n: int = 40) -> list:
    rnd = random.Random(7)          # semilla fija: siempre salen iguales
    flakes = []
    for _ in range(n):
        size = rnd.randint(4, 10)
        flakes.append(
            rx.box(
                style={
                    "position": "absolute",
                    "top": "0",
                    "left": f"{rnd.randint(0, 100)}%",
                    "width": f"{size}px",
                    "height": f"{size}px",
                    "borderRadius": "50%",
                    "background": "white",
                    "opacity": round(rnd.uniform(0.5, 0.95), 2),
                    "filter": "blur(0.5px)",
                    # duración, y retraso negativo para que ya estén cayendo al activarse
                    "animation": f"vortex-snow-fall {rnd.randint(8, 18)}s linear -{rnd.randint(0, 15)}s infinite",
                }
            )
        )
    return flakes

_FLAKES = _flakes()

def snow_overlay(active) -> rx.Component:
    return rx.cond(
        active,
        rx.box(
            rx.el.style(KEYFRAMES),
            *_FLAKES,
            position="fixed",
            top="0",
            left="0",
            width="100%",
            height="100%",
            overflow="hidden",
            z_index="9998",
            style={"pointerEvents": "none"},   # no bloquea los clics de la página
        ),
    )