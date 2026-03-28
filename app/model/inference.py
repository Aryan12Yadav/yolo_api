import cv2
import numpy as np
from app.model.loader import ModelLoader
from app.config.settings import predictions_collection
from datetime import datetime
from bson import ObjectId
from app.config.settings import predictions_collection
from datetime import datetime


# ----------- CATEGORY LOGIC -----------
def classify_property(total_rooms):
    if total_rooms < 3:
        return "Small Unit"
    elif 3 <= total_rooms <= 6:
        return f"{total_rooms-1}BHK"
    elif 6 < total_rooms <= 10:
        return "Banglow"
    elif 10 < total_rooms <= 20:
        return "Mansion"
    else:
        return "Hotel"


# ----------- MAIN INFERENCE FUNCTION -----------
def run_inference(image_bytes):

    # 1. Load model
    model = ModelLoader.get_model()

    # 2. Convert bytes → image
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # 3. Run YOLO
    results = model(img, conf=0.25)

    # 4. Initialize counts
    counts = {"door": 0, "window": 0, "room": 0}

    # 5. Count detections
    for r in results:
        for cls in r.boxes.cls:
            name = model.names[int(cls)]
            counts[name] += 1

    # 6. Property classification
    total_rooms = counts["room"]
    property_type = classify_property(total_rooms)

    

    # 7. Final response
    # return {
    #     "rooms": counts["room"],
    #     "doors": counts["door"],
    #     "windows": counts["window"],
    #     "type": property_type
    # }

    result_data = {
    "rooms": counts["room"],
    "doors": counts["door"],
    "windows": counts["window"],
    "type": property_type    
    }

    prediction_id = save_prediction(result_data)

    return {
        **result_data,
        "id":prediction_id
    }


def save_prediction(data):
    data_copy = data.copy()  

    data_copy["timestamp"] = datetime.utcnow()
    result = predictions_collection.insert_one(data_copy)

    return str(result.inserted_id)
