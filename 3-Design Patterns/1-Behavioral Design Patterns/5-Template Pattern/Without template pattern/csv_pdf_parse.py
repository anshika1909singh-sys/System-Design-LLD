class CSVParser:
    def parse(self):
        self.openFile()

        print("Parsing CSV File")

        self.closeFile()

    def openFile(self):
        print("Opening a file")

    def closeFile(self):
        print("Closing a file")


class PDFParser:
    def parse(self):
        self.openFile()

        print("Parsing PDF File")

        self.closeFile()

    def openFile(self):
        print("Opening a file")

    def closeFile(self):
        print("Closing a file")


pdf = PDFParser()
pdf.parse()
 # If we have many parsing file type, we have to repeat the same code, and if anything is wrong in one code, we have to fix it in every parsing code.
 # Hard to Maintain
 # Violates DRY ( Don't Repeat Yourself) principle