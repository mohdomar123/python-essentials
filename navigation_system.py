def log_navigation(func):
    def wrapper(*args, **kwargs):
        print(f"Starting navigation:")
        result = func(*args, **kwargs)
        print(f"Finished Navigation:")
        return result

    return wrapper


class NavigationSystem:

    def __init__(self, current_location):
        self.current_location = current_location

    @log_navigation
    def navigate_to(self, destination):
        print(f"Starting route from {self.current_location} to {destination}")
        self.current_location = destination
        return f"Arrived at {destination}"

    @log_navigation
    def recalculate_route(self, new_destination):
        print(f"New route from {self.current_location} to {new_destination}")
        self.current_location = new_destination
        return f"Route updated to {new_destination}"


if __name__ == '__main__':
    nav = NavigationSystem("Home")
    print(nav.navigate_to("Office"))
    print(nav.recalculate_route("Store"))
