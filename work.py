from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout 
from kivy.uix.button import Button 
from kivy.uix.label import Label
from kivy.uix.image import Image 
from kivy.core.window import Window

layout = BoxLayout(orientation="vertical", padding="20dp", spacing="20dp")

class Menu(Screen):
    def __init__(self, kwargs):
        super.__init__(**kwargs)

    def go_menu(self, *args):
        self.manager.current = "menu"

    def go_game(self, *args):
        self.manager.current = "game"

    def go_setting(self, *args):
        self.manager.current = "settings"

    def exit_app(self, *args):
        app.stop()

class Settings(Screen):
    def __init__(self, kwargs):
        super.__init__(**kwargs)

class Game(Screen):
    def __init__(self, kwargs):
        super.__init__(**kwargs)
    

lbl_title = Label(text="Main Menu", font_size="40sp", size_hint=(1,0.2))
btn_play = Button(text="PLAY", size_hint=(1, 0.15), font_size="20sp")
btn_play.bind(on_pressed=self.go_game)
layout.add_widget(lbl_title)
layout.add_widget(btn_play)

class MediumApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Menu(name="menu"))
        sm.add_widget(Settings(name="setting"))
        sm.add_widget(Game(name="game"))
        return sm
app = MediumApp()
app.run()
