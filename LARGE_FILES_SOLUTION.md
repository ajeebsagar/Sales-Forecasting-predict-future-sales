# 📦 Large Files Solution

Your model file is **1.3GB** which exceeds GitHub's 100MB limit. Here are solutions:

## 🎯 Recommended Solutions

### Solution 1: Use Git LFS (Easiest)

Git Large File Storage handles large files automatically.

**Setup:**
```bash
# Install Git LFS
# Windows: Download from https://git-lfs.github.com/
# Mac: brew install git-lfs
# Linux: sudo apt-get install git-lfs

# Initialize Git LFS
git lfs install

# Track large files
git lfs track "models/*.pkl"
git lfs track "*.pkl"

# Add .gitattributes
git add .gitattributes

# Commit and push normally
git add .
git commit -m "Add models with Git LFS"
git push
```

**Pros:**
- ✅ Works seamlessly with GitHub
- ✅ No code changes needed
- ✅ Free for public repos (1GB storage, 1GB bandwidth/month)

**Cons:**
- ⚠️ Requires Git LFS installation
- ⚠️ Limited free bandwidth

---

### Solution 2: Compress Model

Reduce model size with compression.

**Run:**
```bash
python compress_model.py
```

This will:
- Load your model
- Compress it (level 9)
- Save as `best_model_compressed.pkl`
- Show size reduction

**If still too large**, reduce model complexity in `src/train_model.py`:

```python
# Change from:
model = XGBRegressor(n_estimators=100, max_depth=7)

# To:
model = XGBRegressor(n_estimators=50, max_depth=5)
```

Then retrain:
```bash
python main.py
```

---

### Solution 3: External Storage (Best for Production)

Upload model to cloud storage and download on app startup.

#### Option A: Google Drive

1. **Upload model to Google Drive**
2. **Get shareable link** (Anyone with link can view)
3. **Extract file ID** from link:
   ```
   https://drive.google.com/file/d/FILE_ID_HERE/view
   ```

4. **Update app.py**:

```python
import gdown
import os

@st.cache_resource
def load_model():
    """Download and load model from Google Drive"""
    model_path = 'models/best_model.pkl'
    
    if not os.path.exists(model_path):
        st.info("📥 Downloading model (first time only)...")
        file_id = "YOUR_FILE_ID_HERE"
        url = f"https://drive.google.com/uc?id={file_id}"
        gdown.download(url, model_path, quiet=False)
    
    model = joblib.load(model_path)
    feature_columns = joblib.load('models/feature_columns.pkl')
    return model, feature_columns
```

5. **Add to requirements.txt**:
```
gdown>=4.7.0
```

#### Option B: Hugging Face Hub

1. **Create account**: [huggingface.co](https://huggingface.co)
2. **Upload model**:
```bash
pip install huggingface_hub
python -c "from huggingface_hub import HfApi; api = HfApi(); api.upload_file(path_or_fileobj='models/best_model.pkl', path_in_repo='best_model.pkl', repo_id='YOUR_USERNAME/sales-forecasting')"
```

3. **Update app.py**:
```python
from huggingface_hub import hf_hub_download

@st.cache_resource
def load_model():
    model_path = hf_hub_download(
        repo_id="YOUR_USERNAME/sales-forecasting",
        filename="best_model.pkl"
    )
    model = joblib.load(model_path)
    return model
```

#### Option C: AWS S3 / Azure Blob

For production deployments, use cloud storage:
- AWS S3
- Azure Blob Storage
- Google Cloud Storage

---

### Solution 4: Simplify Model

Train a smaller, faster model.

**Edit `src/train_model.py`**:

```python
def train_xgboost(self, n_estimators: int = 30,  # Reduced from 100
                 max_depth: int = 5,              # Reduced from 7
                 learning_rate: float = 0.1,
                 random_state: int = 42):
```

**Retrain**:
```bash
python main.py
```

**Benefits:**
- ✅ Smaller file size
- ✅ Faster predictions
- ✅ Lower memory usage
- ⚠️ Slightly lower accuracy (usually minimal)

---

## 🎯 Quick Decision Guide

**Choose based on your needs:**

| Solution | Best For | Difficulty | Cost |
|----------|----------|------------|------|
| Git LFS | Quick deployment | Easy | Free* |
| Compress | Moderate size reduction | Easy | Free |
| Google Drive | Simple cloud storage | Medium | Free |
| Hugging Face | ML model hosting | Medium | Free |
| Simplify Model | Fastest solution | Easy | Free |
| AWS/Azure | Production apps | Hard | Paid |

*Git LFS: 1GB free storage, 1GB bandwidth/month

---

## 📝 Recommended Workflow

**For this project, I recommend:**

1. **Try Git LFS first** (easiest):
```bash
git lfs install
git lfs track "models/*.pkl"
git add .gitattributes
git add .
git commit -m "Add models with Git LFS"
git push
```

2. **If Git LFS doesn't work**, use Google Drive:
```bash
# Upload model to Google Drive manually
# Update app.py with download code (see above)
# Remove models/*.pkl from git
git rm --cached models/best_model.pkl
echo "models/*.pkl" >> .gitignore
git commit -m "Use external model storage"
git push
```

3. **For production**, consider Hugging Face or AWS S3

---

## 🧪 Test Your Solution

After implementing:

```bash
# Test locally
streamlit run app.py

# Check file sizes
ls -lh models/

# Verify deployment readiness
python prepare_deployment.py
```

---

## 📞 Need Help?

- **Git LFS**: [git-lfs.github.com](https://git-lfs.github.com/)
- **Hugging Face**: [huggingface.co/docs](https://huggingface.co/docs)
- **Streamlit Forum**: [discuss.streamlit.io](https://discuss.streamlit.io)

---

**Choose your solution and deploy! 🚀**
