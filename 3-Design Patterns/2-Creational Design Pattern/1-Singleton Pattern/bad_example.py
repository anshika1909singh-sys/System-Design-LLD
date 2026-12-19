class Logger:
    def __init__(self, file_name):
        self.file_name = file_name
        self.log_count = 0

    def log(self, text):
        print(f"Logger is logging in {self.file_name}")
        self.log_count += 1


log1 = Logger("app.log")
log2 = Logger("app.log")
log3 = Logger("app.log")

log1.log("User is doing transaction")
log2.log("Staff is working") 
log3.log("Bank is under service")  

print(id(log1))
print(id(log2))
print(id(log3))