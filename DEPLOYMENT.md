# 🚀 Streamlit Cloud Deployment Guide

Complete guide to deploy your Sales Forecasting project on Streamlit Cloud.

## 📋 Prerequisites

1. **GitHub Account** - Create one at [github.com](https://github.com)
2. **Streamlit Cloud Account** - Sign up at [streamlit.io/cloud](https://streamlit.io/cloud)
3. **Trained Model** - Run `python main.py` locally first to generate the model

## 🔧 Pre-Deployment Steps

### Step 1: Train Your Model Locally

Before deploying, you MUST train the model locally:

```bash
# Activate your environment
conda activate aiBuild

# Train the model (this creates models/best_model.pkl)
python main.py
```

This will create:
- `models/best_model.pkl` - Trained model
- `models/feature_columns.pkl` - Feature definitions
- `visualizations/*.png` - Sample visualizations

### Step 2: Prepare Your Repository

1. **Initialize Git Repository** (if not already done):
```bash
git init
git add .
git commit -m "Initial commit: Sales Forecasting Project"
```

2. **Create GitHub Repository**:
   - Go to [github.com/new](https://github.com/new)
   - Name: `sales-forecasting-app`
   - Description: "AI-powered sales forecasting system"
   - Make it Public (required for free Streamlit Cloud)
   - Don't initialize with README (you already have one)

3. **Push to GitHub**:
```bash
git remote add origin https://github.com/YOUR_USERNAME/sales-forecasting-app.git
git branch -M main
git push -u origin main
```

**IMPORTANT**: Make sure these files are committed:
- ✅ `app.py` - Main Streamlit app
- ✅ `requirements.txt` - Python dependencies
- ✅ `models/best_model.pkl` - Trained model
- ✅ `models/feature_columns.pkl` - Feature columns
- ✅ `.streamlit/config.toml` - Streamlit configuration
- ✅ `src/` folder - All source code
- ✅ `archive/train.csv` - Dataset (if size < 100MB)

### Step 3: Handle Large Files (Optional)

If your dataset is too large (>100MB), you have options:

**Option A: Use Git LFS (Large File Storage)**
```bash
# Install Git LFS
git lfs install

# Track large files
git lfs track "archive/*.csv"
git lfs track "models/*.pkl"

# Add and commit
git add .gitattributes
git commit -m "Add Git LFS tracking"
git push
```

**Option B: Use External Storage**
- Upload data to Google Drive, Dropbox, or AWS S3
- Modify `app.py` to download data on startup
- Store download URL in `.streamlit/secrets.toml`

**Option C: Use Sample Data**
- Create a smaller sample dataset for demo
- Add data upload feature in the app

## 🌐 Deploy to Streamlit Cloud

### Step 1: Sign In to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "Sign in with GitHub"
3. Authorize Streamlit Cloud to access your repositories

### Step 2: Deploy Your App

1. Click "New app" button
2. Fill in the deployment form:
   - **Repository**: `YOUR_USERNAME/sales-forecasting-app`
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - **App URL**: Choose a custom URL (e.g., `sales-forecasting-demo`)

3. Click "Advanced settings" (optional):
   - **Python version**: 3.11 (matches runtime.txt)
   - **Secrets**: Add any API keys if needed

4. Click "Deploy!"

### Step 3: Wait for Deployment

- Initial deployment takes 5-10 minutes
- Streamlit Cloud will:
  - Clone your repository
  - Install dependencies from `requirements.txt`
  - Start your app
  - Provide a public URL

### Step 4: Access Your App

Once deployed, you'll get a URL like:
```
https://YOUR_USERNAME-sales-forecasting-app-main-app-abc123.streamlit.app
```

Share this URL with anyone!

## 📁 Required Files Checklist

Ensure these files are in your repository:

```
✅ app.py                          # Main Streamlit application
✅ requirements.txt                # Python dependencies
✅ .streamlit/config.toml          # Streamlit configuration
✅ .streamlit/secrets.toml         # Secrets (optional)
✅ runtime.txt                     # Python version
✅ packages.txt                    # System packages (if needed)
✅ setup.sh                        # Setup script (optional)
✅ models/best_model.pkl           # Trained model
✅ models/feature_columns.pkl      # Feature definitions
✅ src/*.py                        # Source code modules
✅ archive/train.csv               # Dataset (or use external)
✅ README.md                       # Documentation
✅ .gitignore                      # Git ignore rules
```

## 🔐 Managing Secrets

If you need API keys or sensitive data:

1. **Local Development**:
   - Add secrets to `.streamlit/secrets.toml`
   - This file is in `.gitignore` (not pushed to GitHub)

2. **Streamlit Cloud**:
   - Go to your app settings
   - Click "Secrets" section
   - Add secrets in TOML format:
   ```toml
   api_key = "your-secret-key"
   database_url = "your-db-url"
   ```

3. **Access in Code**:
   ```python
   import streamlit as st
   api_key = st.secrets["api_key"]
   ```

## 🎨 Customizing Your Deployment

### Custom Domain (Pro Feature)

Streamlit Cloud Pro allows custom domains:
1. Upgrade to Pro plan
2. Add your domain in app settings
3. Configure DNS records

### Environment Variables

Add to `.streamlit/config.toml`:
```toml
[server]
headless = true
port = 8501
maxUploadSize = 200

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
```

## 🐛 Troubleshooting

### Issue 1: "Module not found" Error

**Solution**: Ensure all dependencies are in `requirements.txt`
```bash
pip freeze > requirements.txt
```

### Issue 2: "File not found" Error

**Solution**: Check file paths are relative, not absolute
```python
# ❌ Bad
data = pd.read_csv('C:/Users/name/project/data.csv')

# ✅ Good
data = pd.read_csv('archive/train.csv')
```

### Issue 3: App Crashes on Startup

**Solution**: Check logs in Streamlit Cloud dashboard
- Click "Manage app"
- View "Logs" tab
- Fix errors shown

### Issue 4: Large File Size

**Solution**: Reduce file sizes
```bash
# Compress model
import joblib
joblib.dump(model, 'model.pkl', compress=3)

# Sample dataset
data = data.sample(frac=0.1)  # Use 10% of data
```

### Issue 5: Slow Loading

**Solution**: Optimize with caching
```python
@st.cache_data
def load_data():
    return pd.read_csv('data.csv')

@st.cache_resource
def load_model():
    return joblib.load('model.pkl')
```

## 🔄 Updating Your Deployed App

To update your app:

```bash
# Make changes locally
git add .
git commit -m "Update: description of changes"
git push

# Streamlit Cloud auto-deploys on push!
```

Or manually trigger reboot:
1. Go to Streamlit Cloud dashboard
2. Click "Reboot app"

## 📊 Monitoring Your App

### View Analytics

Streamlit Cloud provides:
- **Viewer count**: Number of active users
- **Resource usage**: CPU, memory, bandwidth
- **Logs**: Real-time application logs
- **Errors**: Stack traces and error messages

### Performance Tips

1. **Use caching**: `@st.cache_data` and `@st.cache_resource`
2. **Lazy loading**: Load data only when needed
3. **Optimize data**: Use parquet instead of CSV
4. **Limit data size**: Sample large datasets
5. **Async operations**: Use `st.spinner()` for long operations

## 💰 Pricing

**Free Tier**:
- ✅ Unlimited public apps
- ✅ 1 GB RAM per app
- ✅ Community support
- ❌ No custom domains
- ❌ Limited resources

**Pro Tier** ($20/month):
- ✅ Private apps
- ✅ More resources
- ✅ Custom domains
- ✅ Priority support
- ✅ Team collaboration

## 🎯 Best Practices

1. **Test Locally First**: Always test with `streamlit run app.py` before deploying
2. **Use Git Branches**: Develop on feature branches, deploy from main
3. **Monitor Logs**: Check logs regularly for errors
4. **Optimize Performance**: Use caching and lazy loading
5. **Document Well**: Keep README.md updated
6. **Version Control**: Tag releases with git tags
7. **Security**: Never commit secrets to GitHub

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-community-cloud)
- [Streamlit Forum](https://discuss.streamlit.io)
- [GitHub Actions for CI/CD](https://github.com/features/actions)

## 🎉 Example Deployment Commands

Complete workflow:

```bash
# 1. Train model locally
python main.py

# 2. Test app locally
streamlit run app.py

# 3. Commit changes
git add .
git commit -m "Ready for deployment"

# 4. Push to GitHub
git push origin main

# 5. Deploy on Streamlit Cloud (via web interface)
# Visit: https://share.streamlit.io
```

## 🌟 Showcase Your App

After deployment:
1. Share URL on social media
2. Add to your portfolio
3. Submit to [Streamlit Gallery](https://streamlit.io/gallery)
4. Write a blog post about your project

## 📞 Support

- **Streamlit Forum**: [discuss.streamlit.io](https://discuss.streamlit.io)
- **GitHub Issues**: Report bugs in your repo
- **Documentation**: [docs.streamlit.io](https://docs.streamlit.io)

---

**Your app is ready to deploy! 🚀**

Follow these steps and your Sales Forecasting system will be live on the internet in minutes!
