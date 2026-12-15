from text_memento import TextMemento

class TextEditor:
    def __init__(self):
        self.__text = ""

    def write(self, new_text):
        self.__text += new_text

    def get_text(self):
        return self.__text
    
    def save(self) -> TextMemento:
        return TextMemento(self.__text)

    def restore(self, tm:TextMemento):
        self.__text=tm.get_saved_text()

# Initially 
# text_editor = TextEditor()
# text_editor.write("Hello")
# text_editor.write("World")
# print(text_editor.get_text)

   