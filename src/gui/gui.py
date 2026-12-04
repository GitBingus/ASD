from .. import *


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        w, h = self._get_screen_dim()

        self.title("Pharmacy Management System")
        self.geometry(f"{(w // 2)}x{(h // 2)}")

    # gets screen size, for geometry
    def _get_screen_dim(self):
        w: int = self.winfo_screenwidth()
        h: int = self.winfo_screenheight()

        return w, h

def run():
    gui = App()
    gui.mainloop()