from core.ui.element import UIElement
from core.ui.type import WIDGET

class CenterText(UIElement):
    def __init__(self,system,id,position,text,font_size=30):
        self.system = system
        self.id = id
        self.font = self.system.font.get_font(font_size)
        self.position=position
        self.text = text
        self.type = WIDGET.CENTERTEXT
        super().__init__(self.type,position=position)

    def draw(self):
        lines = self.text.split("\n")
        surface_height = self.system.window.get_height()
        surface_width = self.system.window.get_width()

        total_height = len(lines) * self.font.get_height() * 1.2
        start_y = surface_height // 2 - total_height // 2

        for i, line in enumerate(lines):
            surf = self.font.render(line, True, (255, 255, 255))
            rect = surf.get_rect(center=(surface_width // 2,
                                         start_y + i * self.font.get_height() * 1.1))
            self.system.window.blit(surf, rect)
