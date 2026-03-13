from injector import inject

from core.entity.notification_service import NotificationService


class OrderProcessor:
    @inject
    def __init__(self, notifier: NotificationService):
        self.notifier = notifier

    def process(self, order_id: int):
        print(f"Processando pedido {order_id}...")
        self.notifier.send(f"Pedido {order_id} finalizado com sucesso!")