'''
13. Smart Device System
Device
SmartDevice(Device)
SmartTV(SmartDevice)

Add WiFi support.
'''
class Devise:
  def __init__(self, devise_id, name, model):
    self._devise_id = devise_id
    self._name = name
    self._model = model

  def display_device_details(self):
    print(f"Devise Id : {self._devise_id} Name : {self._name} Model : {self._model}")

  def power_off(self):
    print(f"Devise is trun off...")

  def power_on(self):
    print(f"Devise is trun on...")

class SmartDevise(Devise):
  def __init__(self, devise_id, name, model, os):
    super().__init__(devise_id, name, model)
    self._operating_system = os
    self._is_connected = False

  def connect(self):
    self._is_connected = True

  def disconnect(self):
    self._is_connected = False

  def display_smart_device_details(self):
    super().display_device_details()
    print(f"Operating System : {self._operating_system}\n Is connected : {self._is_connected}")

class SmartTV(SmartDevise):
  def __init__(self, devise_id, name, model, os, screen_size, resolution):
    super().__init__(devise_id, name, model, os)
    self._screan_size = screen_size
    self._resolution = resolution
    self._wifi_enabled = False

  def enable_wifi(self):
    self._wifi_enabled = True
    print(f"Smart device connected to WiFi...")

  def disable_wifi(self):
    self._wifi_enabled = False
    print(f"Smart device disconnected to WiFi...")

  def display_tv_details(self):
    super().display_smart_device_details()
    print(f"Screan Size : {self._screan_size}\nResolution : {self._resolution}\nWifi Enable : {self._wifi_enabled}")

print(f"====== DEVICE DETAILS =======")
d1 = Devise(101, "Samsung", "D100")
d1.display_device_details()
d1.power_on()
d1.power_off()

print(f"====== SMART DEVICE DETAILS =======")
sd1 = SmartDevise(102, "Sony", "S200", "Android")
sd1.display_smart_device_details()
sd1.connect()
sd1.disconnect()

print(f"====== SMART TV DETAILS =======")
stv1 = SmartTV(103, "LG", "OLED55", "webOS", "55 inches", "4K")
stv1.display_tv_details()
stv1.enable_wifi()
stv1.disable_wifi()
  