"""Student module (TODOs 1-2): loads the pretrained object detector and runs it on a photo."""
from vision import load_model


def initialize_detector():
    """Return a ready detector. The app takes care of reusing it."""
    return load_model()


def detect_objects(model, photo):
    """Return raw predictions for this decoded RGB photo."""
    return model.predict(photo)