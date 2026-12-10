from peewee import Model, CharField
from .db import db


class Result(Model):
    name = CharField()
    result = CharField()

    class Meta:
        database = db