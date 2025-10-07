---
title: Tree Detection YOLOv7
emoji: 🌳
colorFrom: green
colorTo: blue
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
license: mit
---

# 🌳 Tree Detection with YOLOv7

Advanced AI-powered tree detection in aerial and satellite imagery using YOLOv7 deep learning model.

## Features

- 🎯 **Accurate Detection:** State-of-the-art YOLOv7 model fine-tuned for tree detection
- 📊 **Detailed Statistics:** Tree count, confidence scores, and processing metrics
- 🔲 **Tiling Support:** Process large images efficiently with automatic tiling
- ⚡ **Fast Processing:** Results in 2-10 seconds
- 📈 **Beautiful Visualization:** Bounding boxes with confidence scores

## How to Use

1. **Upload an Image:** Drag and drop or click to upload an aerial/satellite image
2. **Optional:** Enable tiling for very large images (>2048px)
3. **Click "Detect Trees":** Wait for processing
4. **View Results:** See detected trees with bounding boxes and detailed statistics

## Best Practices

- Use high-resolution aerial or satellite imagery for best results
- Enable tiling for images larger than 2048x2048 pixels
- Supported formats: JPG, PNG, TIFF

## Technology Stack

- **Model:** YOLOv7 (Custom trained)
- **Framework:** PyTorch
- **Interface:** Gradio
- **Image Processing:** OpenCV
- **Platform:** Hugging Face Spaces

## Use Cases

- 🌲 Forest inventory and management
- 🌍 Environmental monitoring
- 🏞️ Land use assessment
- 📈 Deforestation tracking
- 🌳 Urban tree mapping

## Model Information

This YOLOv7 model has been specifically fine-tuned for tree detection in aerial imagery. It provides:
- High accuracy with confidence scores
- Fast inference time
- Support for various image sizes
- Robust performance across different landscapes

## Local Development

```bash
git clone https://huggingface.co/spaces/YOUR_USERNAME/tree-detection
cd tree-detection
pip install -r requirements.txt
python app.py
```

Visit http://localhost:7860 to use the app locally.

## Credits

Built with [YOLOv7](https://github.com/WongKinYiu/yolov7), [Gradio](https://gradio.app/), and [Hugging Face Spaces](https://huggingface.co/spaces).
