from emailService import EmailService
from smsService import SMSservice

class NotificationService:
# high level module is tightly coupled with low level modules
    def __init__(self):
        self.emailService = EmailService()
        self.smsService = SMSservice()

    def notifybyemail(self, message):
        self.emailService.send(message)

    def notifybySMS(self, message):
        self.smsService.send(message)
# if we want to add one more service like whatsapp, we have to add it here, which make it less flexible
# issue in testing

ns = NotificationService()
ns.notifybyemail("Good day")
ns.notifybySMS("Enjoy")
        