from counterfit_connection import CounterFitConnection
import time
from counterfit_shims_grove.grove_light_sensor_v1_2 import GroveLightSensor

CounterFitConnection.init('127.0.0.1', 5000)

light_sensor = GroveLightSensor(65)

while True:
    light = light_sensor.light
    print('Light level:', light)
    time.sleep(1)