from fastapi import FastAPI\napp = FastAPI(title="booklend-personal-book-lending-tracker")\n\n@app.get("/")\nasync def root():\n    return {"status": "ok"}
