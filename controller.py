import pyfirmata

comport='COM5'

board=pyfirmata.Arduino(comport)


led_1=board.get_pin('d:8:o')
led_2=board.get_pin('d:9:o')
led_3=board.get_pin('d:10:o')
led_4=board.get_pin('d:11:o')
led_5=board.get_pin('d:12:o')

def led(fingerUp):
    """Light one LED per raised finger, regardless of which fingers are up."""
    count = sum(bool(finger) for finger in fingerUp)
    for index, pin in enumerate((led_1, led_2, led_3, led_4, led_5)):
        pin.write(int(index < count))
