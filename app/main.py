from fastapi import FastAPI, UploadFile, File, HTTPException
from app.model.inference import run_inference

app = FastAPI(title="Floor Plan Analyzer API")


# Health check (important for production)
@app.get("/")
def home():
    return {"message": "API is running"}


# Prediction endpoint
@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        result = run_inference(contents)

        return {
            "status": "success",
            "data": result
        }

    except Exception as e:
        print("ERROR:", str(e))    
        return {
            "status": "error",
            "message": str(e)
        }