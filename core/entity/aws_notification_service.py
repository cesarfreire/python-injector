from core.entity.notification_service import NotificationService


class AWSNotificationService(NotificationService):
    def send(self, message: str):
        print(f"[AWS SNS] Mensagem enviada para o tópico: {message}")