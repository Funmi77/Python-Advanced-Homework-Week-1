class Weather:
    def __init__(self, city):
        self.city = city
        self.temp = 0
        self.condition = "Unknown"

    def set_weather(self, temp, condition):
        self.temp = temp
        self.condition = condition

    def display_weather(self):
        print(f"Weather in {self.city}:")
        print(f"Temperature: {self.temp}°C")
        print(f"Condition: {self.condition}")

if __name__ == "__main__":
    weather = Weather("Paris")
    weather.set_weather(27, "Sunny")
    weather.display_weather()
