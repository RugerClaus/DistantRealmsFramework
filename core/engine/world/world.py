from core.engine.world.loader import MapLoader
from core.engine.world.camera import Camera
from core.engine.world.mechanics.environment.environment import Environment

class World:

    def __init__(self, system,world_name=None):
        self.system = system
        self.world_name = world_name
        self.environment = None
        self.maps = []
        self.camera = Camera()
        self.map_loader = None

        self.loading = False
        self.load_progress = 0
        self.load_message = ""

        self.load_start_time = 0
        self.load_time = 0
        
    def load_world(self):
        if not self.map_loader:
            return

        for map in self.maps:
            map.unload()

        if self.world_name is not None:
            path = (
                f"enginepersistence/world/{self.world_name}.json"
            )

        self.maps = self.map_loader.load(path)

    def is_map_visible(self, map):
        if map.wrap_x or map.wrap_y:
            return True

        camera_x = self.camera.x if map.camera_follow_x else 0
        camera_y = self.camera.y if map.camera_follow_y else 0

        view_x, view_y, view_width, view_height = self.camera.get_view()

        if not map.camera_follow_x:
            view_x = 0

        if not map.camera_follow_y:
            view_y = 0

        left = map.world_x - camera_x
        right = left + map.map_width

        top = map.world_y - camera_y
        bottom = top + map.map_height

        return (
            right > view_x and
            left < view_x + view_width and
            bottom > view_y and
            top < view_y + view_height
        )
    
    def scale(self):
        for map in self.maps:
            map.scale()

    def update(self):
        self.camera.update()
        self.environment.update()

        for map in self.maps:
            if self.is_map_visible(map):
                map.load()
                map.update()
            else:
                map.unload()

    def toggle_map_grid(self, name, color=None, width=None):
        for map in self.maps:
            print(map.name)
            if map.name == name:
                map.toggle_grid(color, width)
                
    def draw(self):
        self.environment.draw()
        for map in self.maps:
            if self.is_map_visible(map):
                map.draw(self.camera)

    def clean_up_states(self):
        self.system.clean_up_states([self.environment.season.state.state])

    def start_environment(self):

        self.loading = True
        self.load_progress = 0
        self.load_message = "Creating environment..."

        self.load_start_time = self.system.time.performance_time()

        self.environment = Environment(self.system,self)

        self.load_progress = 0.25
        self.load_message = "Preparing maps..."

        self.map_loader = MapLoader(
            self.system,
            self.environment
        )

        self.load_progress = 0.50
        self.load_message = "Loading map files..."

        self.load_world()

        self.load_progress = 1.0
        self.load_message = "Complete"

        self.load_time = (
            self.system.time.performance_time()
            - self.load_start_time
        )

        self.loading = False

        print(
            f"World loaded in {self.load_time:.3f}s"
        )