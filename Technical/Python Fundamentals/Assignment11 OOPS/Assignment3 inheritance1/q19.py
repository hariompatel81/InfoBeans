'''
19. Mobile Phone Hierarchy
Phone
Smartphone
AndroidPhone

Add Android features.
'''
class Phone:
  def __init__(self, brand, model, price, battry_capacity):
    self._brand = brand
    self._model = model
    self._price = price
    self._battry_capacity = battry_capacity

  def display_phone_details(self):
    print(f"Brand : {self._brand}\nModel : {self._model}\nPrice : {self._price}\nBattry Capacity : {self._battry_capacity}")

  def make_call(self, contact_number):
    print(f"Calling to {contact_number}...")

  def send_message(self, contact_number, message):
    print(f"{message} sended to {contact_number}...")

class Smartphone(Phone):
  def __init__(self, brand, model, price, battry_capacity, os, storage, ram):
    super().__init__(brand, model, price, battry_capacity)
    self._operating_system = os
    self._storage = storage
    self._ram = ram

  def display_smartphone_details(self):
    super().display_phone_details()
    print(f"Operating System : {self._operating_system}\nStorage : {self._storage}\nRAM : {self._ram}")

  def install_app(self, app_name):
    print(f"{app_name} installed...")

  def take_photo(self):
    print(f"Photo Clicked...")

class AndroidPhone(Smartphone):
  def __init__(self, brand, model, price, battry_capacity, os, storage, ram, android_version, google_account, play_store_enabled):
    super().__init__(brand, model, price, battry_capacity, os, storage, ram)
    self._android_version = android_version
    self._google_account = google_account
    self._play_store_enabled = play_store_enabled

  def install_from_play_store(self, app_name):
    if self._play_store_enabled:
      super().install_app(app_name)
    else:
      print(f"This app is not playstore enabled...")

  def check_android_update(self, current_version):
    if self._android_version > current_version:
      print(f"New Updates Available...")
    else:
      print(f"No Updates...")

  def enable_devloper_option(self):
    print('Devloper option enabled...')

  def display_android_details(self):
    super().display_smartphone_details()
    print(f"Android Version : {self._android_version}\nGoogle Account : {self._google_account}\nPlay Store Enabled : {self._play_store_enabled}")

ap1 = AndroidPhone("Redmi 5G", "Note 10T 5G", 11000, "5000MGH", "Android", 64, 4, 12, "yes", True)
ap1.display_android_details()
ap1.enable_devloper_option()
ap1.check_android_update(13)
ap1.install_from_play_store("Phonepay")
