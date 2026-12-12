
__version__ = "1.0.0"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.02, 0.03, 0.08, 1)

class RasulClient(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=20
        )

        layout.add_widget(Label(
            text="[b]RASUL CLIENT[/b]",
            markup=True,
            font_size=38,
            color=(0, 0.8, 1, 1)
        ))

        layout.add_widget(Label(
            text="Minecraft Bedrock Edition",
            font_size=18
        ))

        layout.add_widget(Button(
            text="PLAY",
            font_size=25
        ))

        layout.add_widget(Button(
            text="SETTINGS",
            font_size=20
        ))

        return layout

RasulClient().run()
