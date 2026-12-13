'''
32. Database Interface

Methods:

connect()
disconnect()

Implement:

MySQL
MongoDB
PostgreSQL
'''
from abc import ABC, abstractmethod

class Interface(ABC):
  @abstractmethod
  def connect(self):
    pass

  @abstractmethod
  def disconnect(self):
    pass

class MySQL(Interface):
  def connect(self):
    print("MySQL connected...")

  def disconnect(self):
    print("MySQL disconnected...")

class MongoDB(Interface):
  def connect(self):
    print("MongoDB connected...")

  def disconnect(self):
    print("MongoDB disconnected...")
class PostgreSQL(Interface):
  def connect(self):
    print("PostgreSQL connected...")

  def disconnect(self):
    print("PostgreSQL disconnected...")

m1 = MySQL()
m1.connect()
m1.disconnect()

mongo = MongoDB()
mongo.connect()
mongo.disconnect()

p1 = PostgreSQL()
p1.connect()
p1.disconnect()
