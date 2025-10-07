# 🤗 Deploy to Hugging Face Spaces - Complete Guide

## Why Hugging Face Spaces?

✅ **Perfect for ML models** - Designed specifically for machine learning applications  
✅ **Free GPU option** - Can run on free GPU (though CPU is fine for this)  
✅ **Easy deployment** - Connects directly to GitHub  
✅ **Built-in Gradio support** - Perfect for interactive ML demos  
✅ **No cold starts** - Your app stays warm

---

## 📋 Step-by-Step Deployment

### **Step 1: Create Hugging Face Account** (2 minutes)

1. Go to: **https://huggingface.co/**
2. Click **"Sign Up"** (top right)
3. Create account with email or GitHub
4. Verify your email

---

### **Step 2: Create a New Space** (3 minutes)

1. Once logged in, click your profile picture (top right)
2. Click **"New Space"**
3. Fill in the details:

   **Space name:** `tree-detection` (or any name you like)

   **License:** `MIT`

   **Select the SDK:** Click **"Gradio"** ⭐ (IMPORTANT!)

   **Space hardware:** `CPU basic` (Free) - This is enough!

   **Visibility:** Choose `Public` or `Private`

4. Click **"Create Space"**

---

### **Step 3: Connect to GitHub** (5 minutes)

After creating the Space, you'll see instructions. Here's what to do:

#### **Option A: Using Git (Recommended)**

1. **Clone your Hugging Face Space:**

   ```bash
   cd ~/Desktop
   git clone https://huggingface.co/spaces/YOUR_USERNAME/tree-detection
   cd tree-detection
   ```

   Replace `YOUR_USERNAME` with your Hugging Face username

2. **Copy files from your project:**

   ```bash
   # Copy YOLOv7 code
   cp -r ~/Desktop/tree-detection/yolov7 .

   # Copy model
   cp ~/Desktop/tree-detection/best.pt .

   # Copy Hugging Face specific files
   cp ~/Desktop/tree-detection/app_hf.py app.py
   cp ~/Desktop/tree-detection/requirements_hf.txt requirements.txt
   cp ~/Desktop/tree-detection/README_HF.md README.md
   ```

3. **Create .gitattributes for large file (IMPORTANT!):**

   ```bash
   echo "*.pt filter=lfs diff=lfs merge=lfs -text" > .gitattributes
   ```

4. **Install Git LFS and track the model:**

   ```bash
   git lfs install
   git lfs track "*.pt"
   ```

5. **Commit and push:**
   ```bash
   git add .
   git commit -m "Initial commit - Tree Detection with YOLOv7"
   git push
   ```

#### **Option B: Using Hugging Face Web UI (Easier but slower)**

1. On your Space page, click **"Files"** tab
2. Click **"Add file"** → **"Upload files"**
3. Upload these files one by one:
   - Rename `app_hf.py` to `app.py` and upload
   - Rename `requirements_hf.txt` to `requirements.txt` and upload
   - Rename `README_HF.md` to `README.md` and upload
   - Upload `best.pt` (model file - 71MB)
   - Upload entire `yolov7/` folder

⚠️ **Note:** For `best.pt`, you may need to use Git LFS. The web UI will prompt you if needed.

---

### **Step 4: Wait for Build** (5-10 minutes)

1. After uploading/pushing, Hugging Face will automatically start building
2. Go to **"Logs"** tab to see progress
3. You'll see:
   - Installing dependencies
   - Loading model
   - Starting Gradio app
4. When you see: `Running on public URL: https://...` - **IT'S READY!** ✅

---

### **Step 5: Test Your Space** 🎉

1. Click on **"App"** tab
2. You'll see your Tree Detection interface!
3. Upload a test image
4. Click "Detect Trees"
5. See the results!

Your Space URL will be:

```
https://huggingface.co/spaces/YOUR_USERNAME/tree-detection
```

---

## 🚨 Common Issues & Solutions

### Issue 1: Model file too large (71MB)

**Solution:** Use Git LFS (Large File Storage)

```bash
# Install Git LFS
brew install git-lfs  # On Mac
# or
sudo apt-get install git-lfs  # On Linux

# Initialize Git LFS
git lfs install

# Track the model file
git lfs track "*.pt"

# Add, commit, and push
git add .gitattributes best.pt
git commit -m "Add model with LFS"
git push
```

### Issue 2: Build fails with "Module not found"

**Solution:** Check `requirements.txt` includes all dependencies

Make sure your `requirements.txt` has:

```
gradio==4.44.0
torch==2.0.1
opencv-python-headless==4.8.1.78
...
```

### Issue 3: CUDA out of memory

**Solution:** Use CPU or upgrade Space hardware

In your Space settings:

- Go to **"Settings"**
- Change **"Space hardware"** to `CPU basic` (free)
- Or upgrade to GPU if you have credits

### Issue 4: Can't find yolov7 modules

**Solution:** Make sure `yolov7/` folder is uploaded with all files

The folder structure should be:

```
your-space/
├── app.py
├── requirements.txt
├── README.md
├── best.pt
└── yolov7/
    ├── models/
    ├── utils/
    └── ...
```

---

## 🎯 Quick Commands Reference

```bash
# Clone your HF Space
git clone https://huggingface.co/spaces/YOUR_USERNAME/tree-detection

# Setup Git LFS
git lfs install
git lfs track "*.pt"

# Add files
git add .

# Commit
git commit -m "Your message"

# Push to Hugging Face
git push
```

---

## 🔧 Alternative: Direct GitHub Integration

You can also connect your GitHub repo directly:

1. In your Space, click **"Settings"**
2. Under **"Repository"**, click **"Connect to GitHub"**
3. Select your `tree_detection` repository
4. Choose which files to sync
5. Enable **"Auto-sync"**

This way, any push to GitHub automatically updates your Space!

---

## 💰 Pricing

- **CPU Basic:** FREE ✅
- **CPU Upgraded:** ~$0.60/hour
- **GPU T4:** ~$0.60/hour
- **GPU A10G:** ~$3.15/hour

**For this app, FREE CPU is enough!** 🎉

---

## 📊 After Deployment

### Share Your Space:

- Direct link: `https://huggingface.co/spaces/YOUR_USERNAME/tree-detection`
- Embed in websites
- Share on social media

### Monitor Usage:

- Check **"Analytics"** tab for views and usage
- See **"Logs"** for any errors

### Update Your Space:

Just push to the repository:

```bash
git add .
git commit -m "Update"
git push
```

---

## 🎉 You're Done!

Your tree detection app is now live on Hugging Face Spaces!

**Next:** You don't need to deploy frontend to Vercel anymore - Hugging Face provides the complete UI! 🚀

Share your Space URL and let others use your tree detection model!

---

## 📚 Helpful Links

- **Hugging Face Docs:** https://huggingface.co/docs/hub/spaces
- **Gradio Docs:** https://gradio.app/docs/
- **Git LFS:** https://git-lfs.github.com/
- **Your Spaces:** https://huggingface.co/spaces
