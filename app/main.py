from fastapi import FastAPI, UploadFile, File
import gzip

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Compression API is live!"}

@app.post("/compress")
async def compress_file(file: UploadFile = File(...)):
    content = await file.read()
    compressed = gzip.compress(content)
    return {"original_size": len(content), "compressed_size": len(compressed)}

@app.post("/decompress")
async def decompress_file(file: UploadFile = File(...)):
    content = await file.read()
    decompressed = gzip.decompress(content)
    return {"decompressed_size": len(decompressed)}
