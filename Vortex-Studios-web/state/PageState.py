import asyncio
import reflex as rx


class PageState(rx.State):
    loading: bool = True

    @rx.event
    async def cargar(self):
        self.loading = True
        await asyncio.sleep(1.5)   # aquí iría tu carga real
        self.loading = False