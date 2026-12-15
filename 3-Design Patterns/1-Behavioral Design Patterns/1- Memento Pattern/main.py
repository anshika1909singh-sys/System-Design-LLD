from text_memento import TextMemento
from text_editor import TextEditor
from history import History


text_editor = TextEditor()
history = History()

text_editor.write("Hello")
text_editor.write(" World")
print(text_editor.get_text())
history.save_state(text_editor.save())

text_editor.write(" Good")
text_editor.write(" Bye")
history.save_state(text_editor.save())

history.get_history()

print("-----------")
print(history.undo().get_saved_text())

text_editor.restore(history.undo())
print(text_editor.get_text())

