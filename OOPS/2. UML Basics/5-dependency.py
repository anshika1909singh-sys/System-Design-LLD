class Document:
    def __init__(self, title, content, pages):
        self.title = title
        self.content = content
        self.pages = pages

    def get_title(self):
        return self.title

    def get_content(self):
        return self.content

    def get_pages(self):
        return self.pages

# Printer class depends on Document class to print the document details. This is an example of dependency relationship.
class Printer:

    def __init__(self, model):
        self.model = model

    def print_document(self, document):
        print(f"Printing Document: {document.get_title()}")
        print(f"Content: {document.get_content()}")
        print(f"Pages: {document.get_pages()}")

# Example usage
doc = Document("Sample Document", "This is a sample document content.", 5)
printer = Printer("HP LaserJet")
printer.print_document(doc) 