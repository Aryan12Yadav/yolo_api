from ultralytics import YOLO
from app.config.settings import settings

class ModelLoader:
    _model = None  # shared class variable

    @classmethod
    def get_model(cls):
        if cls._model is None:
            print("Loading YOLO model...")
            cls._model = YOLO(settings.MODEL_PATH)
        return cls._model