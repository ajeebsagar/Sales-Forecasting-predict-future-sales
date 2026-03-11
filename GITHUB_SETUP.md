# 🐙 GitHub Setup Guide

Quick guide to push your project to GitHub for Streamlit Cloud deployment.

## 🚀 Quick Start (5 Minutes)

### Step 1: Train Your Model First

```bash
# Activate environment
conda activate aiBuild

# Train the model (REQUIRED before deployment)
python main.py
```

This creates the necessary model files that will be deployed.

### Step 2: Check Deployment Readiness

```bash
# Run the deployment checker
python prepare_deployment.py
```

Fix any issues reported before proceeding.

### Step 3: Initialize Git Repository

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Sales Forecasting Project"
```

### Step 4: Create GitHub Repository

1. Go to [github.com/new](https://github.com/new)
2. Fill in:
   - **Repository name**: `sales-forecasting-app`
   - **Description**: "AI-powered sales forecasting with Streamlit"
   - **Visibility**: Public (required for free Streamlit Cloud)
   - **Initialize**: Leave unchecked (you already have files)
3. Click "Create repository"

### Step 5: Push to GitHub

Replace `YOUR_USERNAME` with your GitHub username:

```bash
# Add remote
git remote add origin https://github.com/YOUR_USERNAME/sales-forecasting-app.git

# Rename branch to main
git branch -M main

# Push
git push -u origin main
```

### Step 6: Verify on GitHub

Visit your repository URL:
```
https://github.com/YOUR_USERNAME/sales-forecasting-app
```

Check that these files are present:
- ✅ app.py
- ✅ requirements.txt
- ✅ models/best_model.pkl
- ✅ src/ folder
- ✅ archive/train.csv

## 🔐 Authentication

If prompted for credentials:

### Option 1: Personal Access Token (Recommended)

1. Go to [github.com/settings/tokens](https://github.com/settings/tokens)
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (full control)
4. Copy the token
5. Use token as password when pushing

### Option 2: SSH Key

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH Keys → New SSH Key
```

Then use SSH URL:
```bash
git remote set-url origin git@github.com:YOUR_USERNAME/sales-forecasting-app.git
```

## 📦 Handling Large Files

### Check File Sizes

```bash
# Check model size
ls -lh models/best_model.pkl

# Check data size
ls -lh archive/train.csv

# Total repository size
du -sh .
```

### If Files Are Too Large (>100MB)

**Option 1: Git LFS (Large File Storage)**

```bash
# Install Git LFS
git lfs install

# Track large files
git lfs track "*.pkl"
git lfs track "*.csv"

# Add .gitattributes
git add .gitattributes

# Commit and push
git add .
git commit -m "Add Git LFS"
git push
```

**Option 2: Compress Models**

```python
# In your code, use compression
import joblib
joblib.dump(model, 'model.pkl', compress=3)
```

**Option 3: External Storage**

Upload large files to:
- Google Drive
- Dropbox
- AWS S3
- Hugging Face Hub

Then download in app.py on startup.

## 🔄 Updating Your Repository

After making changes:

```bash
# Check status
git status

# Add changes
git add .

# Commit with message
git commit -m "Update: description of changes"

# Push to GitHub
git push
```

Streamlit Cloud will automatically redeploy!

## 🐛 Common Issues

### Issue: "Permission denied"

**Solution**: Set up authentication (see above)

### Issue: "Repository not found"

**Solution**: Check repository URL and your username
```bash
git remote -v  # View current remote
git remote set-url origin https://github.com/YOUR_USERNAME/sales-forecasting-app.git
```

### Issue: "Large files detected"

**Solution**: Use Git LFS or reduce file size
```bash
# Remove large file from git
git rm --cached large_file.csv
git commit -m "Remove large file"

# Add to .gitignore
echo "large_file.csv" >> .gitignore
```

### Issue: "Merge conflict"

**Solution**: Pull first, then push
```bash
git pull origin main --rebase
git push origin main
```

## 📋 Pre-Push Checklist

Before pushing to GitHub:

- [ ] Model trained: `python main.py` completed
- [ ] App tested: `streamlit run app.py` works
- [ ] Deployment check passed: `python prepare_deployment.py`
- [ ] All files committed: `git status` shows clean
- [ ] .gitignore configured correctly
- [ ] No secrets in code
- [ ] README.md updated

## 🎯 What Gets Deployed

These files will be deployed to Streamlit Cloud:

```
✅ app.py                    # Main app
✅ requirements.txt          # Dependencies
✅ models/best_model.pkl     # Trained model
✅ models/feature_columns.pkl
✅ src/*.py                  # Source code
✅ archive/train.csv         # Dataset
✅ .streamlit/config.toml    # Config
✅ runtime.txt               # Python version
```

These files are NOT deployed (in .gitignore):

```
❌ .streamlit/secrets.toml   # Secrets (add in Streamlit Cloud)
❌ __pycache__/              # Python cache
❌ .env                      # Environment variables
❌ venv/                     # Virtual environment
```

## 🌐 Next Step: Deploy to Streamlit Cloud

After pushing to GitHub:

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click "New app"
4. Select your repository
5. Set main file: `app.py`
6. Click "Deploy!"

See `DEPLOYMENT.md` for detailed Streamlit Cloud instructions.

## 📞 Need Help?

- **Git Issues**: [git-scm.com/doc](https://git-scm.com/doc)
- **GitHub Help**: [docs.github.com](https://docs.github.com)
- **Streamlit Forum**: [discuss.streamlit.io](https://discuss.streamlit.io)

---

**Ready to push! 🚀**

Your code will be on GitHub in minutes, ready for Streamlit Cloud deployment.
