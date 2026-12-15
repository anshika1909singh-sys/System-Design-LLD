from notificationService import NotificationService
from smsService import SMSService
from emailService import EmailService

sms = SMSService()
ns = NotificationService(sms)

ns.notify("hey")