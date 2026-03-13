from injector import Module, singleton

from core.entity.console_notification_service import ConsoleNotificationService
from core.entity.notification_service import NotificationService


class DevModule(Module):
    def configure(self, binder):
        binder.bind(NotificationService, to=ConsoleNotificationService, scope=singleton)