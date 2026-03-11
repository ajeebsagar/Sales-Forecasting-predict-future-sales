# ✅ Streamlit Cloud Deployment Checklist

Use this checklist to ensure smooth deployment.

## 📋 Pre-Deployment Checklist

### 1. Local Setup
- [ ] Conda environment activated: `conda activate aiBuild`
- [ ] All dependencies installed: `pip install -r requirements.txt`
- [ ] Model trained successfully: `python main.py` completed
- [ ] App tested locally: `streamlit run app.py` works

### 2. Files Generated
- [ ] `models/best_model.pkl` exists (trained model)
- [ ] `models/feature_columns.pkl` exists (feature definitions)
- [ ] `visualizations/` folder has generated plots
- [ ] `data/future_forecast.csv` exists (optional)

### 3. Required Files Present
- [ ] `app.py` - Main Streamlit application
- [ ] `requirements.txt` - Python dependencies
- [ ] `runtime.txt` - Python version specification
- [ ] `.streamlit/config.toml` - Streamlit configuration
- [ ] `packages.txt` - System packages (if needed)
- [ ] `README.md` - Project documentation
- [ ] `DEPLOYMENT.md` - Deployment guide
- [ ] `.gitignore` - Git ignore rules

### 4. Source Code
- [ ] `src/__init__.py`
- [ ] `src/preprocess.py`
- [ ] `src/feature_engineering.py`
- [ ] `src/eda.py`
- [ ] `src/train_model.py`
- [ ] `src/forecast.py`

### 5. Data Files
- [ ] `archive/train.csv` (check size < 100MB)
- [ ] If > 100MB, plan for external storage or Git LFS

## 🔧 Configuration Checklist

### 1. Update .gitignore
- [ ] Ensure models are NOT ignored (comment out `models/*.pkl`)
- [ ] Ensure data is NOT ignored if small (comment out `archive/*.csv`)
- [ ] Keep `.streamlit/secrets.toml` ignored

### 2. Check File Paths
- [ ] All paths are relative (not absolute)
- [ ] No hardcoded paths like `C:/Users/...`
- [ ] Use `os.path.join()` for cross-platform compatibility

### 3. Dependencies
- [ ] All imports are in `requirements.txt`
- [ ] Version numbers are compatible
- [ ] No local-only packages

## 🌐 GitHub Setup Checklist

### 1. Initialize Git
```bash
git init
git add .
git commit -m "Initial commit: Sales Forecasting Project"
```
- [ ] Git repository initialized
- [ ] All files committed

### 2. Create GitHub Repository
- [ ] GitHub account created
- [ ] New repository created (public for free tier)
- [ ] Repository name: `sales-forecasting-app` (or your choice)

### 3. Push to GitHub
```bash
git remote add origin https://github.com/YOUR_USERNAME/sales-forecasting-app.git
git branch -M main
git push -u origin main
```
- [ ] Remote added
- [ ] Code pushed to GitHub
- [ ] Verify files on GitHub web interface

### 4. Verify on GitHub
- [ ] All source files visible
- [ ] Models folder present with .pkl files
- [ ] Data folder present (if applicable)
- [ ] README.md displays correctly

## 🚀 Streamlit Cloud Deployment Checklist

### 1. Account Setup
- [ ] Streamlit Cloud account created at [share.streamlit.io](https://share.streamlit.io)
- [ ] Signed in with GitHub
- [ ] GitHub access authorized

### 2. Deploy App
- [ ] Clicked "New app" button
- [ ] Selected correct repository
- [ ] Selected `main` branch
- [ ] Set main file path to `app.py`
- [ ] Chosen custom URL (optional)

### 3. Advanced Settings (Optional)
- [ ] Python version set to 3.11
- [ ] Secrets added (if needed)
- [ ] Environment variables configured

### 4. Deployment
- [ ] Clicked "Deploy!" button
- [ ] Waiting for deployment (5-10 minutes)
- [ ] No errors in deployment logs

## ✅ Post-Deployment Checklist

### 1. Verify Deployment
- [ ] App URL is accessible
- [ ] All pages load correctly
- [ ] No error messages displayed
- [ ] Data loads successfully
- [ ] Model predictions work

### 2. Test Functionality
- [ ] Overview page displays metrics
- [ ] Data Analysis page shows charts
- [ ] Model Performance page loads
- [ ] Forecast page generates predictions
- [ ] Future Prediction page works
- [ ] CSV download works

### 3. Performance Check
- [ ] App loads in reasonable time (< 30 seconds)
- [ ] No timeout errors
- [ ] Caching works properly
- [ ] Memory usage is acceptable

### 4. Documentation
- [ ] README.md is up to date
- [ ] Deployment URL added to README
- [ ] Screenshots added (optional)
- [ ] Usage instructions clear

## 🐛 Troubleshooting Checklist

If deployment fails, check:

### Common Issues
- [ ] All dependencies in `requirements.txt`
- [ ] No syntax errors in code
- [ ] File paths are relative
- [ ] Model files are committed
- [ ] Data files are accessible
- [ ] No missing imports
- [ ] Python version compatible

### Check Logs
- [ ] Viewed deployment logs in Streamlit Cloud
- [ ] Identified error messages
- [ ] Fixed errors locally
- [ ] Pushed fixes to GitHub
- [ ] Rebooted app in Streamlit Cloud

## 📊 File Size Checklist

Check file sizes before deployment:

```bash
# Check model size
ls -lh models/best_model.pkl

# Check data size
ls -lh archive/train.csv

# Check total repository size
du -sh .
```

### Size Limits
- [ ] Individual files < 100MB (GitHub limit)
- [ ] Total repository < 1GB (recommended)
- [ ] If too large, use Git LFS or external storage

## 🔐 Security Checklist

- [ ] No API keys in code
- [ ] No passwords in code
- [ ] Secrets in `.streamlit/secrets.toml` (not committed)
- [ ] Sensitive data not in repository
- [ ] `.env` files in `.gitignore`

## 📱 Sharing Checklist

After successful deployment:
- [ ] Test app URL in different browsers
- [ ] Test on mobile device
- [ ] Share URL with team/stakeholders
- [ ] Add to portfolio
- [ ] Post on social media (optional)
- [ ] Submit to Streamlit Gallery (optional)

## 🔄 Update Workflow Checklist

For future updates:
- [ ] Make changes locally
- [ ] Test with `streamlit run app.py`
- [ ] Commit changes: `git commit -m "Update: description"`
- [ ] Push to GitHub: `git push`
- [ ] Verify auto-deployment on Streamlit Cloud
- [ ] Test deployed app

## 📞 Support Resources

If you need help:
- [ ] Check [Streamlit Documentation](https://docs.streamlit.io)
- [ ] Search [Streamlit Forum](https://discuss.streamlit.io)
- [ ] Review deployment logs
- [ ] Check GitHub repository settings
- [ ] Verify file permissions

---

## 🎉 Final Check

Before going live:
- [ ] All checklist items completed
- [ ] App tested thoroughly
- [ ] Documentation updated
- [ ] Team notified
- [ ] Backup of local files created

**Ready to deploy! 🚀**

---

## 📝 Deployment Notes

**Date**: _______________

**Repository URL**: _______________

**Streamlit App URL**: _______________

**Issues Encountered**: 
_______________________________________________
_______________________________________________

**Resolution**: 
_______________________________________________
_______________________________________________

**Deployment Time**: _______________ minutes

**Status**: ⭐ Success / ⚠️ Issues / ❌ Failed
