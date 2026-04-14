from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
import kivy


class MyRoot(BoxLayout):

    def __init__(self):
        super(MyRoot, self).__init__()


    def calc_symbol(self, symbol):
        if self.calc_field.text == "0" and symbol in "0123456789()/*.-+":
            self.calc_field.text = symbol
        else:
            self.calc_field.text += symbol

    def clear(self):
        self.calc_field.text = ""

    def get_result(self):
        self.calc_field.text = str(eval(self.calc_field.text))



class calc(App):

    def build(self):
        return MyRoot()

calc = calc()
calc.run()
