class NavigationSystem:
    """Base navigation system class"""

    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type
        self.current_location = None

    def calculate_route(self, start, destination):
        """Basic route calculation"""
        print(f"Calculating standard route from {start} to {destination}")
        return ["Main Road", "Highway", "Destination"]

    def get_speed_limit(self):
        """Default speed limit"""
        return 60

    def display_map(self):
        print("Displaying standard map view")


class CarNavigation(NavigationSystem):
    """Navigation for passenger cars"""

    def __init__(self):
        super().__init__("Car")

    def calculate_route(self, start, destination):
        """Override to prefer highways for cars"""
        print(f"[Car Navigation] Finding fastest route from {start} to {destination}")
        print("Preferring highways and toll roads")
        return ["Local Street", "Highway Entrance", "Highway", "Exit", "Destination"]

    def get_speed_limit(self):
        """Cars can use higher speed limits"""
        return 120


class TruckNavigation(NavigationSystem):
    """Navigation for commercial trucks"""

    def __init__(self):
        super().__init__("Truck")
        self.weight_limit = None

    def calculate_route(self, start, destination):
        """Override to avoid restricted routes"""
        print(f"[Truck Navigation] Planning truck-safe route from {start} to {destination}")
        print("Avoiding low bridges and weight-restricted roads")
        return ["Truck Route", "Industrial Highway", "Truck Stop", "Destination"]

    def get_speed_limit(self):
        """Trucks have lower speed limits"""
        return 80

    def display_map(self):
        """Override to show truck-specific info"""
        super().display_map()  # Call parent method
        print("Showing: Truck stops, weigh stations, height restrictions")


class BicycleNavigation(NavigationSystem):
    """Navigation for bicycles"""

    def __init__(self):
        super().__init__("Bicycle")

    def calculate_route(self, start, destination):
        """Override to prefer bike lanes"""
        print(f"[Bicycle Navigation] Finding safest bike route from {start} to {destination}")
        print("Preferring bike lanes and low-traffic roads")
        return ["Bike Lane", "Park Path", "Residential Street", "Destination"]

    def get_speed_limit(self):
        """Bicycles have no speed limit"""
        return None

    def display_map(self):
        """Override to show bike-specific features"""
        print("Displaying map with bike lanes and elevation data")


# Testing the navigation systems
def test_navigation_systems():
    print("=" * 60)
    print("NAVIGATION SYSTEM TESTING - Method Overriding Demo")
    print("=" * 60)

    # Create different navigation instances
    car_nav = CarNavigation()
    truck_nav = TruckNavigation()
    bike_nav = BicycleNavigation()

    vehicles = [
        ("Car", car_nav),
        ("Truck", truck_nav),
        ("Bicycle", bike_nav)
    ]

    # Test route calculation (overridden method)
    for name, nav in vehicles:
        print(f"\n--- {name} Navigation Test ---")
        route = nav.calculate_route("Home", "Office")
        print(f"Route: {' -> '.join(route)}")

        speed = nav.get_speed_limit()
        if speed:
            print(f"Max Speed: {speed} km/h")
        else:
            print("Max Speed: No limit")

        print("\nMap Display:")
        nav.display_map()
        print()


# Run the test
if __name__ == "__main__":
    test_navigation_systems()
