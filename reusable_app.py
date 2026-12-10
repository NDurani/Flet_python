import flet as ft
from flet import *

class IncrementCounter():
    def __init__(self, text: str, start_number: int= 0):
        
        # super().__init__()
        self.text = text
        self.counter = start_number
        self.text_number: Text = Text(value=str(start_number), size=40)
        
    def increment(self, e: ControlEvent):
        self.counter += 1
        self.text_number.value = str(self.counter)
        self.text_number.update()

    def build(self):
        return Row(controls=[ft.Button(content=self.text, on_click=self.increment), 
                             self.text_number],
                             alignment=MainAxisAlignment.SPACE_BETWEEN,
                             width=300)

def main(page: Page):
    page.title = 'Reusable App'
    page.horizontal_alignment = 'center'
    page.vertical_alignment = 'center'
    


    p = IncrementCounter('People')
    a = IncrementCounter('Animals', 10)
    k = IncrementCounter('Kids')

    page.add(p.build(), a.build(), k.build())

if __name__ == '__main__':
    ft.run(main)