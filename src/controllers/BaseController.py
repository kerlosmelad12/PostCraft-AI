from helper import get_settings
from pathlib import Path
import os

class BaseController:

    def __init__(self):

        self.settings= get_settings()
        self.base_dir = os.path.dirname(os.path.dirname(__file__))
        self.audio_dir=os.path.join(self.base_dir,"assets/audios")
        self.links_dir=os.path.join(self.base_dir,"assets/links")

