import sys, os
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.lang import Builder
from kivy.core.window import Window

# Set window size
Window.size = (400, 600)

# Load .kv file safely for both dev mode and PyInstaller exe
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # When running from the bundled exe
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))  # Normal dev run
    return os.path.join(base_path, relative_path)

# Load KV layout file
Builder.load_file(resource_path('unitconverter.kv'))

class Unit(Widget):

    def numpress(self, num):
        prior = self.ids.unit.text
        
        if prior == '0':
            self.ids.unit.text = num
        else:
            self.ids.unit.text = prior + num

    def to_fahrenheit(self):
        prior = float(self.ids.unit.text)
        far = (prior*9)/5
        far = far+32
        self.ids.unit.text = str(far)
        
    def to_celsius(self):
        prior = float(self.ids.unit.text)
        cel = (prior - 32) * 5 / 9
        self.ids.unit.text = str(cel)

    def Backspace(self):
        prior = self.ids.unit.text
        self.ids.unit.text = prior[:-1]

    def Clear(self):
        self.ids.unit.text = '0'

class default(App):
    def build(self):
        return Unit()

default().run()