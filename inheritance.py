# 9. Inheritance

class Mobile:
    def __init__(self,screen,network):
        self.screen=screen
        self.network=network

class Apple(Mobile):
    def __init__(self):
        super().__init__("Touch","5G")

class Samsung(Mobile):
    def __init__(self):
        super().__init__("Touch","4G")

a = Apple()
s = Samsung()

print(a.network, s.network)
