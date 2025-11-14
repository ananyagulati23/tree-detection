"""
FastAPI Backend for Tree Detection
Wraps the detection logic from app_fullstack_hf.py
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import torch
import cv2
import numpy as np
import time
from PIL import Image
import os
import base64
from io import BytesIO
from typing import Optional

# Import YOLOv7 utilities
try:
    from models.experimental import attempt_load
    from utils.general import non_max_suppression, scale_coords
    YOLO_AVAILABLE = True
except ImportError as e:
    print(f"Warning: YOLOv7 modules not found: {e}")
    YOLO_AVAILABLE = False

# Initialize FastAPI app
app = FastAPI(title="Tree Detection API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for model
device = None
model = None
model_loaded = False

def load_model():
    """Load YOLOv7 model"""
    global device, model, model_loaded
    
    if not YOLO_AVAILABLE:
        raise Exception("YOLOv7 modules not available")
    
    try:
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"Using device: {device}")
        
        model_path = 'best.pt'
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found: {model_path}")
        
        model = attempt_load(model_path, map_location=device)
        model.eval()
        model_loaded = True
        print("YOLOv7 model loaded successfully!")
        
    except Exception as e:
        print(f"Error loading model: {e}")
        model_loaded = False
        raise

def safe_load_image(image_data):
    """Safely load image"""
    if isinstance(image_data, np.ndarray):
        return image_data
    elif isinstance(image_data, Image.Image):
        return np.array(image_data)
    else:
        return None

def preprocess_image(img0):
    """Preprocess image for YOLOv7 inference"""
    img = cv2.resize(img0, (640, 640))
    img = img[:, :, ::-1].transpose(2, 0, 1)
    img = torch.from_numpy(np.ascontiguousarray(img)).to(device).float() / 255.0
    img = img.unsqueeze(0)
    return img

def draw_detections(img0, detections):
    """Draw bounding boxes on image"""
    img_draw = img0.copy()
    
    if detections is None or len(detections) == 0:
        return img_draw
    
    for *xyxy, conf, cls in detections:
        x1, y1, x2, y2 = map(int, xyxy)
        cv2.rectangle(img_draw, (x1, y1), (x2, y2), (0, 255, 0), 3)
        label = f'Tree: {conf:.2f}'
        
        # Draw label background
        (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        cv2.rectangle(img_draw, (x1, y1 - 20), (x1 + w, y1), (0, 255, 0), -1)
        cv2.putText(img_draw, label, (x1, y1-5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
    
    return img_draw

def create_tiles(image, tile_size=1024, overlap=100):
    """Create tiles from large image"""
    height, width = image.shape[:2]
    tiles = []
    step = tile_size - overlap
    
    for y in range(0, height, step):
        for x in range(0, width, step):
            y1, y2 = y, min(y + tile_size, height)
            x1, x2 = x, min(x + tile_size, width)
            
            tile = image[y1:y2, x1:x2]
            
            if tile.shape[0] < 100 or tile.shape[1] < 100:
                continue
                
            if tile.shape[0] < tile_size or tile.shape[1] < tile_size:
                padded_tile = np.zeros((tile_size, tile_size, 3), dtype=np.uint8)
                padded_tile[:tile.shape[0], :tile.shape[1]] = tile
                tile = padded_tile
            
            tiles.append({
                'tile': tile,
                'position': (x, y),
                'original_size': (y2 - y1, x2 - x1)
            })
    
    return tiles

def merge_detections(all_detections, tile_positions, original_shape):
    """Merge detections from multiple tiles"""
    merged_detections = []
    
    for tile_detections, (tile_x, tile_y) in zip(all_detections, tile_positions):
        if tile_detections is not None and len(tile_detections):
            for *xyxy, conf, cls in tile_detections:
                x1, y1, x2, y2 = xyxy
                x1 += tile_x
                y1 += tile_y
                x2 += tile_x
                y2 += tile_y
                
                if (0 <= x1 < original_shape[1] and 0 <= y1 < original_shape[0] and
                    0 <= x2 < original_shape[1] and 0 <= y2 < original_shape[0]):
                    merged_detections.append([x1, y1, x2, y2, conf, cls])
    
    return merged_detections

def detect_trees_api(image, use_tiling=False):
    """
    Main detection function - adapted for API response
    Returns data in format expected by frontend
    """
    if not model_loaded:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    if image is None:
        raise HTTPException(status_code=400, detail="No image provided")
    
    try:
        start_time = time.time()
        
        # Convert to numpy array
        img0 = safe_load_image(image)
        if img0 is None:
            raise HTTPException(status_code=400, detail="Invalid image format")
        
        # Convert RGB to BGR for OpenCV
        if len(img0.shape) == 3 and img0.shape[2] == 3:
            img0_bgr = cv2.cvtColor(img0, cv2.COLOR_RGB2BGR)
        else:
            img0_bgr = img0
        
        height, width = img0_bgr.shape[:2]
        processing_method = "single"
        tiles_processed = 0
        
        # Check if should use tiling
        max_size = 2048
        if use_tiling or height > max_size or width > max_size:
            # Use tiling for large images
            processing_method = "tiled"
            tiles = create_tiles(img0_bgr, tile_size=1024, overlap=100)
            tiles_processed = len(tiles)
            
            all_detections = []
            tile_positions = []
            
            for tile_info in tiles:
                tile = tile_info['tile']
                position = tile_info['position']
                
                img = preprocess_image(tile)
                
                with torch.no_grad():
                    pred = model(img, augment=False)[0]
                    pred = non_max_suppression(pred, 0.2, 0.45)[0]
                
                if pred is not None and len(pred):
                    pred[:, :4] = scale_coords(img.shape[2:], pred[:, :4], tile.shape).round()
                
                all_detections.append(pred)
                tile_positions.append(position)
            
            # Merge detections
            merged_detections = merge_detections(all_detections, tile_positions, img0_bgr.shape)
            
            if merged_detections:
                pred = torch.tensor(merged_detections, device=device)
            else:
                pred = None
        else:
            # Process normally
            img = preprocess_image(img0_bgr)
            
            with torch.no_grad():
                pred = model(img, augment=False)[0]
                pred = non_max_suppression(pred, 0.2, 0.45)[0]
            
            if pred is not None and len(pred):
                pred[:, :4] = scale_coords(img.shape[2:], pred[:, :4], img0_bgr.shape).round()
        
        # Calculate results
        tree_count = 0 if pred is None else len(pred)
        processing_time = round(time.time() - start_time, 2)
        
        # Calculate average confidence
        avg_confidence = 0.0
        confidence_distribution = []
        detections_list = []
        
        if pred is not None and len(pred):
            confidences = pred[:, 4].cpu().numpy()
            avg_confidence = round(float(np.mean(confidences)) * 100, 1)
            confidence_distribution = [round(float(c) * 100, 1) for c in confidences]
            
            # Create detections list for frontend
            for detection in pred:
                x1, y1, x2, y2 = detection[:4].cpu().numpy()
                conf = float(detection[4].cpu().numpy())
                detections_list.append({
                    "confidence": round(conf * 100, 2),
                    "bbox": {
                        "x": int(x1),
                        "y": int(y1),
                        "width": int(x2 - x1),
                        "height": int(y2 - y1)
                    }
                })
        
        # Draw detections
        result_img = draw_detections(img0_bgr, pred)
        result_img_rgb = cv2.cvtColor(result_img, cv2.COLOR_BGR2RGB)
        
        # Convert to base64 for frontend
        pil_image = Image.fromarray(result_img_rgb)
        buffered = BytesIO()
        pil_image.save(buffered, format="PNG")
        img_base64 = base64.b64encode(buffered.getvalue()).decode()
        labeled_image_url = f"data:image/png;base64,{img_base64}"
        
        # Create response in format expected by frontend
        response = {
            "treeCount": tree_count,
            "confidence": avg_confidence,
            "processingTime": processing_time,
            "processingMethod": processing_method,
            "labeledImageUrl": labeled_image_url,
            "detections": detections_list
        }
        
        if processing_method == "tiled":
            response["tilesProcessed"] = tiles_processed
        
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error processing image: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

# Load model on startup
@app.on_event("startup")
async def startup_event():
    print("🌳 Loading YOLOv7 Tree Detection Model...")
    try:
        load_model()
        print("✅ Model loaded successfully!")
    except Exception as e:
        print(f"❌ Failed to load model: {str(e)}")
        raise

# Health check endpoint
@app.get("/")
async def root():
    return {
        "status": "ok",
        "message": "Tree Detection API is running",
        "model_loaded": model_loaded,
        "device": str(device) if device else None
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy" if model_loaded else "unhealthy",
        "model_loaded": model_loaded
    }

# Main detection endpoint
@app.post("/api/detect-trees")
async def detect_trees_endpoint(
    file: UploadFile = File(...),
    use_tiling: Optional[bool] = False
):
    """
    Detect trees in uploaded image
    """
    try:
        # Read image file
        contents = await file.read()
        image = Image.open(BytesIO(contents))
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Run detection
        result = detect_trees_api(image, use_tiling=use_tiling)
        
        return JSONResponse(content=result)
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error in endpoint: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

