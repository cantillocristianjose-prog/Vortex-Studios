import reflex as rx

config = rx.Config(
    app_name="Vortex_Studios_web",
    cors_allowed_origins=[
        "http://localhost:3000",
        "https://zgzqn2mv-3000.use2.devtunnels.ms/",
        "https://zgzqn2mv-8000.use2.devtunnels.ms/",
        "https://vortex-studios-web-gold-panda.reflex.run",
        "http://localhost:8000"
    ],
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
        rx.plugins.RadixThemesPlugin(),
    ],
)