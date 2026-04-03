# Handwritten Floor Plan Analyzer

## Project Overview

This project solves a very practical and real-world problem in civil engineering and architecture workflows. Many engineers, students, and field workers still rely on handwritten floor plans. These drawings are often difficult to interpret automatically, especially when it comes to extracting structured information like number of rooms, doors, windows, and the overall property type.

The goal of this project is to build an end-to-end system where a user can upload a handwritten floor plan image, and the system automatically detects structural elements and returns a clean, structured output.

The system identifies:

* number of rooms
* number of doors
* number of windows
* type of property based on layout

The output is returned in a JSON format which can be easily used by other systems.

---

## Problem Statement

Manual interpretation of floor plans has multiple limitations:

* Time consuming
* Error prone
* Not scalable for large datasets
* No structured output for automation

There is no simple system that takes a handwritten drawing and converts it into meaningful structured data.

This project addresses that gap by combining computer vision and backend engineering.

---

## Solution Approach

The solution is built as a pipeline with the following stages:

1. User uploads an image
2. FastAPI backend receives the image
3. YOLO model detects objects in the image
4. Detected objects are counted
5. Business logic is applied to classify property type
6. Result is stored in MongoDB
7. JSON response is returned to the user

---

## Model Details

The model is trained using YOLO (Ultralytics).

Detected classes:

* door
* window
* room

After detection, a counting mechanism is applied to compute totals.

---

## Property Classification Logic

The classification is based on total number of rooms:

* less than 3 rooms → Small Unit
* 3 to 6 rooms → BHK (rooms minus one)
* 6 to 10 rooms → Bungalow
* 10 to 20 rooms → Mansion
* more than 20 rooms → Hotel

This logic is intentionally simple but effective for demonstration and real-world approximation.

---

## Tech Stack

Backend:

* FastAPI

Machine Learning:

* YOLO (Ultralytics)
* PyTorch

Database:

* MongoDB Atlas (cloud database)

Deployment:

* Docker
* Render

Other:

* OpenCV for image processing
* NumPy for data handling

---

## Project Structure

project/

* app/

  * main.py
  * model/
  * config/
  * utils/
  * schemas/
* weights/

  * best.pt
* requirements.txt
* Dockerfile

The code is modular and follows a clean separation of concerns.

---

## Key Engineering Decisions

1. Singleton Model Loader
   The model is loaded only once and reused across requests to avoid performance issues.

2. Clean Inference Pipeline
   Inference logic is separated from API logic to keep the code maintainable.

3. MongoDB Integration
   Every prediction is stored for future analysis and tracking.

4. Docker-based Deployment
   Ensures consistent environment across development and production.

5. CPU-based Inference
   Designed to work without GPU so it can run on standard cloud platforms.

---

## Challenges Faced

1. Dataset Handling
   Matching images and labels correctly required debugging.

2. Model Training Stability
   Initial training had issues with missing labels and incorrect paths.

3. FastAPI File Upload Errors
   Handling multipart data required proper dependency setup.

4. MongoDB ObjectId Issue
   ObjectId is not JSON serializable, which caused runtime errors.

5. Deployment Issues
   CUDA dependencies and OpenCV GUI issues caused build failures on Render.

Each of these issues was solved step by step with debugging and restructuring.

---

## Results

The trained model achieved strong performance:

* high detection accuracy for rooms and doors
* stable predictions across multiple floor plans

The API successfully returns structured output such as:

{
"rooms": 16,
"doors": 14,
"windows": 12,
"type": "Mansion"
}

---

## How to Run Locally

1. Install dependencies
   pip install -r requirements.txt

2. Run server
   uvicorn app.main:app --reload

3. Open browser
   http://127.0.0.1:8000/docs

4. Upload image and test

---

## Deployment

The application is deployed using Docker on Render.

Steps:

* push code to GitHub
* connect repository to Render
* configure environment variables
* deploy using Dockerfile

---

## Future Improvements

* Better classification using semantic understanding instead of simple counting
* Support for more architectural symbols
* Frontend dashboard for visualization
* Integration with GIS or mapping systems
* Real-time processing for large-scale datasets

---

## Conclusion

This project demonstrates how a real-world problem in civil engineering can be solved using machine learning and backend systems.

It is not just a model, but a complete product pipeline:
from data to deployment.

The focus was on building something practical, scalable, and explainable rather than just training a model.

---

## Author

Aryan Yadav
B.Tech Student

This project reflects hands-on experience in:
machine learning, backend development, and deployment.
