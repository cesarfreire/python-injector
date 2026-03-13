import sqlite3

from injector import Injector

from core.entity.configuration import Configuration
from core.entity.request_handler import RequestHandler
from infra.di.binder import configure_for_testing, configure_for_production
from infra.di.database_module import DatabaseModule


def main():
    injector = Injector([configure_for_testing, DatabaseModule()])
    handler = injector.get(RequestHandler)
    print(tuple(map(str, handler.get()[0])))

    print(injector.get(Configuration) is injector.get(Configuration))
    print(injector.get(sqlite3.Connection) is injector.get(sqlite3.Connection))

if __name__ == "__main__":
    main()
