import asyncio
import reflex as rx


class PageState(rx.State):
    paginas_cargadas: list[str] = []      # rutas que ya cargaron en esta sesión

    snow: bool = False

    @rx.event
    def toggle_snow(self):                 # <- nuevo
        self.snow = not self.snow

    @rx.var
    def loading(self) -> bool:
        # True solo si la página actual todavía no ha cargado
        return self.router.page.path not in self.paginas_cargadas

    @rx.event
    async def cargar(self):
        ruta = self.router.page.path
        if ruta in self.paginas_cargadas:
            return                         # ya cargó: no hace nada
        await asyncio.sleep(1.2)           # aquí iría tu carga real
        if ruta not in self.paginas_cargadas:
            self.paginas_cargadas.append(ruta)