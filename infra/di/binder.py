from injector import singleton

from core.entity.configuration import Configuration


def configure_for_testing(binder):
    configuration = Configuration(':memory:')
    binder.bind(Configuration, to=configuration, scope=singleton)

def configure_for_production(binder):
    configuration = Configuration('data.db')
    binder.bind(Configuration, to=configuration, scope=singleton)