from fastapi import FastAPI 

app = FastAPI(
    title = "Side Project Partner Recommender",
    description = "This is a side project that recommends partners based on your skills and interests.",
    version = "1.0.0",
)

#Root endpoint 
@app.get("/")
def root():
    return {
        "message" : "Welcome to the Side Project Partner Recommender API!" , 
        "status" : "running"
    }
    
#Health check endpoint 
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }