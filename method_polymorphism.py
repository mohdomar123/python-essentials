class Car:
    def move(self):
        print("Drive")

class Boat:
    def move(self):
        print("Sail")

class Airplane:
    def move(self):
        print("Fly")

if __name__ == '__main__':
    vehicles =[Car(),Boat(),Airplane()]

    for vehicle in vehicles:
        vehicle.move()

