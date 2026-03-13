from unittest.mock import MagicMock

from core.entity.notification_service import NotificationService
from core.entity.order_processor import OrderProcessor


def test_order_processor_sends_notification():
    mock_notifier = MagicMock(spec=NotificationService)

    processor = OrderProcessor(notifier=mock_notifier)

    processor.process(order_id=99)

    mock_notifier.send.assert_called_once_with("Pedido 99 finalizado com sucesso!")