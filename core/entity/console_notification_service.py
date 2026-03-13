from core.entity.notification_service import NotificationService


class ConsoleNotificationService(NotificationService):
    def send(self, message: str):
        print(f"[LOG] Enviando para o console: {message}")