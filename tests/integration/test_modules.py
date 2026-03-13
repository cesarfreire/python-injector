from injector import Injector, Module, singleton
import pytest
from unittest.mock import MagicMock

from core.entity.notification_service import NotificationService
from core.entity.order_processor import OrderProcessor


class TestModule(Module):
    def configure(self, binder):
        self.mock_notifier = MagicMock(spec=NotificationService)
        binder.bind(NotificationService, to=self.mock_notifier, scope=singleton)


def test_injection_wiring():
    test_module = TestModule()
    injector = Injector([test_module])

    processor = injector.get(OrderProcessor)
    processor.process(456)

    test_module.mock_notifier.send.assert_called_once()