from abc import ABC, abstractmethod

# Interface
class NotificationService(ABC):
    @abstractmethod
    def send(self, to: str, title, body):
        pass

class EmailNotificationService(NotificationService):
    def send(self, to: str, title, body):
        print("\nSending Email through EmailNotificationServcice")
        print(f"To = {to}")
        print(f"Title = {title}")
        print(f"Body = {body}")

class SendGridEmailService:
    def send_email(self, recipient, subject, content):
        print("\nSending Email through SendGridEmailService")
        print(f"Recipient = {recipient}")
        print(f"Subject = {subject}")
        print(f"Content = {content}")

class SendGridAdapter(NotificationService):
    def __init__(self, send_grid_service: SendGridEmailService):
        self.__send_grid_service = send_grid_service

    def send(self, to, title, body):
        self.__send_grid_service.send_email(to, title, body)
    
        
class OrderService:
    def __init__(self, email_service):
        self.__email_service = email_service

    def create_order(self):
        self.__email_service.send("info@gmail.com", "New Order", "Order has been placed")

# email_notification = EmailNotificationService()
# order_service = OrderService(email_notification)
# order_service.create_order()


send_grid_service = SendGridEmailService()
send_grid_adapter = SendGridAdapter(send_grid_service)
order_service = OrderService(send_grid_adapter)
order_service.create_order()