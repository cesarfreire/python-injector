import os

from injector import Injector

from core.entity.order_processor import OrderProcessor
from infra.modules.notification.dev_module import DevModule
from infra.modules.notification.prod_module import ProductionModule


def main():
    env = 'dev'
    module = DevModule() if env == "dev" else ProductionModule()

    injector = Injector([module])
    processor = injector.get(OrderProcessor)
    processor.process(123)

if __name__ == "__main__":
    main()
