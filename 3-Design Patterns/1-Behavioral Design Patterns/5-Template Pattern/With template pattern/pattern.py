from abc import ABC, abstractmethod

class DataParse(ABC):
    def _parse(self):
        self._open()
        self._dataParser()
        self._close()

    def _open(self):
        print("Opening the file")

    def _close(self):
        print("Closing the file")

    @abstractmethod
    def _dataParser(self):
        pass

class CSVParser(DataParse):
    def _dataParser(self):
        print("Parsing CSV File")
    

csv = CSVParser()
csv._parse()


# Now if we want to add one more type of file, we can just create a class with _dataparser method

class PDFParser(DataParse):
    def _dataParser(self):
        print("Parsing PDF File")