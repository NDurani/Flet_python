import flet as ft



class TextEditor():
    def __init__(self):
        self.textfield = ft.TextField(multiline=True, 
                                      autofocus=True, 
                                      border= ft.NoInputBorder(), 
                                      min_lines=10, expand=True, 
                                      on_change=self.save_text, 
                                      content_padding=30, 
                                      cursor_color='yellow')

    def save_text(self, e: ft.ControlEvent):
        with open('save.txt', 'w') as f:
            f.write(self.textfield.value)

    def read_text(self):
        try:
            with open('save.txt', 'r') as f:
                return f.read()
        except FileNotFoundError:
            self.textfield.hint_text = 'Welcome to the Text Editor!'
            return ""


    def build(self):
        self.textfield.value = self.read_text()
        return self.textfield

def main(page: ft.Page):
    page.title = 'Text editor'
    # page.scroll= True

    te = TextEditor()
    page.add(te.build())

if __name__ == '__main__':
    ft.run(main)