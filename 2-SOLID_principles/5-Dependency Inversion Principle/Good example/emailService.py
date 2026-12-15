from notification_channel import NotificationChannel

class EmailService(NotificationChannel):
    def send(self, message):
        print(f"Email is sending {message}")