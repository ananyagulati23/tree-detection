# 🚀 Quick Deploy to Hugging Face - 5 Steps

## ⚡ Super Fast Version (15 minutes total)

### 1️⃣ **Sign Up** (2 min)

- Go to: https://huggingface.co/
- Click "Sign Up"
- Verify email

### 2️⃣ **Create Space** (2 min)

- Click profile → "New Space"
- Name: `tree-detection`
- SDK: **Gradio** ⭐
- Hardware: **CPU basic** (Free)
- Click "Create Space"

### 3️⃣ **Get HF Token** (1 min)

- Go to: https://huggingface.co/settings/tokens
- Click "New token"
- Name: `tree-detection-upload`
- Role: **Write**
- Click "Generate"
- **COPY THE TOKEN!**

### 4️⃣ **Push Your Code** (5 min)

Run these commands in your terminal:

```bash
cd ~/Desktop/tree-detection

# Install Git LFS for large files
brew install git-lfs  # Mac
git lfs install

# Clone your HF Space (replace YOUR_USERNAME!)
cd ~/Desktop
git clone https://huggingface.co/spaces/YOUR_USERNAME/tree-detection hf-space
cd hf-space

# Setup Git LFS
git lfs track "*.pt"
git add .gitattributes

# Copy necessary files
cp ../tree-detection/yolov7 . -r
cp ../tree-detection/best.pt .
cp ../tree-detection/app_hf.py app.py
cp ../tree-detection/requirements_hf.txt requirements.txt
cp ../tree-detection/README_HF.md README.md

# Commit and push
git add .
git commit -m "Deploy tree detection"
git push
```

When asked for password, paste your HF token!

### 5️⃣ **Done!** ✅

- Go to: `https://huggingface.co/spaces/YOUR_USERNAME/tree-detection`
- Wait 5-10 minutes for build
- Your app is LIVE! 🎉

---

## 🎯 Your App URL

```
https://huggingface.co/spaces/YOUR_USERNAME/tree-detection
```

Share it with anyone!

---

## ⚠️ Important Notes

1. **Replace `YOUR_USERNAME`** with your actual Hugging Face username
2. **Use your HF token** (not GitHub token) when pushing
3. **Wait for build** - Check "Logs" tab to see progress
4. **Free tier is enough** - No need to upgrade!

---

## 💡 Need Help?

See detailed guide: `HUGGINGFACE_DEPLOYMENT.md`

---

**That's it! Your tree detection app will be live in ~15 minutes!** 🚀🌳
