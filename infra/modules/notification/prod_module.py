from injector import Module, singleton

from core.entity.aws_notification_service import AWSNotificationService
from core.entity.notification_service import NotificationService


class ProductionModule(Module):
    def configure(self, binder):
        # No servidor real, injetamos a implementação da AWS
        binder.bind(NotificationService, to=AWSNotificationService, scope=singleton)