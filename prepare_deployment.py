"""
Deployment Preparation Script
Checks if your project is ready for Streamlit Cloud deployment
"""

import os
import sys
from pathlib import Path


def check_file_exists(filepath, required=True):
    """Check if a file exists"""
    exists = os.path.exists(filepath)
    status = "✅" if exists else ("❌" if required else "⚠️")
    print(f"{status} {filepath}")
    return exists


def check_file_size(filepath, max_size_mb=100):
    """Check if file size is within limits"""
    if not os.path.exists(filepath):
        return True
    
    size_mb = os.path.getsize(filepath) / (1024 * 1024)
    if size_mb > max_size_mb:
        print(f"   ⚠️  Warning: {filepath} is {size_mb:.1f}MB (limit: {max_size_mb}MB)")
        return False
    else:
        print(f"   ✅ Size: {size_mb:.1f}MB")
        return True


def main():
    """Run deployment readiness checks"""
    
    print("="*70)
    print("🚀 STREAMLIT CLOUD DEPLOYMENT READINESS CHECK")
    print("="*70)
    
    all_good = True
    
    # Check required files
    print("\n📋 Checking Required Files:")
    print("-" * 70)
    
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        '.streamlit/config.toml',
    ]
    
    for file in required_files:
        if not check_file_exists(file, required=True):
            all_good = False
    
    # Check optional files
    print("\n📄 Checking Optional Files:")
    print("-" * 70)
    
    optional_files = [
        'runtime.txt',
        'packages.txt',
        'setup.sh',
        '.gitignore',
        'DEPLOYMENT.md',
    ]
    
    for file in optional_files:
        check_file_exists(file, required=False)
    
    # Check source code
    print("\n💻 Checking Source Code:")
    print("-" * 70)
    
    src_files = [
        'src/__init__.py',
        'src/preprocess.py',
        'src/feature_engineering.py',
        'src/eda.py',
        'src/train_model.py',
        'src/forecast.py',
    ]
    
    for file in src_files:
        if not check_file_exists(file, required=True):
            all_good = False
    
    # Check models
    print("\n🤖 Checking Models:")
    print("-" * 70)
    
    model_files = [
        'models/best_model.pkl',
        'models/feature_columns.pkl',
    ]
    
    models_exist = True
    for file in model_files:
        if not check_file_exists(file, required=True):
            models_exist = False
            all_good = False
    
    if not models_exist:
        print("\n⚠️  Models not found! Run 'python main.py' to train the model first.")
    
    # Check data files
    print("\n📊 Checking Data Files:")
    print("-" * 70)
    
    data_file = 'archive/train.csv'
    if check_file_exists(data_file, required=True):
        check_file_size(data_file, max_size_mb=100)
    else:
        all_good = False
    
    # Check model sizes
    if models_exist:
        print("\n📦 Checking Model Sizes:")
        print("-" * 70)
        for file in model_files:
            check_file_size(file, max_size_mb=100)
    
    # Check for common issues
    print("\n🔍 Checking for Common Issues:")
    print("-" * 70)
    
    # Check if secrets file exists (should not be committed)
    if os.path.exists('.streamlit/secrets.toml'):
        with open('.streamlit/secrets.toml', 'r') as f:
            content = f.read().strip()
            if content and not content.startswith('#'):
                print("⚠️  .streamlit/secrets.toml has content - ensure it's in .gitignore")
            else:
                print("✅ .streamlit/secrets.toml is empty or commented")
    
    # Check requirements.txt
    if os.path.exists('requirements.txt'):
        with open('requirements.txt', 'r') as f:
            reqs = f.read()
            required_packages = ['pandas', 'numpy', 'scikit-learn', 'xgboost', 
                               'matplotlib', 'seaborn', 'streamlit', 'plotly', 'joblib']
            missing = [pkg for pkg in required_packages if pkg not in reqs.lower()]
            if missing:
                print(f"⚠️  Missing packages in requirements.txt: {', '.join(missing)}")
                all_good = False
            else:
                print("✅ All required packages in requirements.txt")
    
    # Summary
    print("\n" + "="*70)
    if all_good:
        print("✅ ALL CHECKS PASSED! Your project is ready for deployment.")
        print("\n📝 Next Steps:")
        print("1. Train model: python main.py")
        print("2. Test locally: streamlit run app.py")
        print("3. Initialize git: git init")
        print("4. Commit files: git add . && git commit -m 'Initial commit'")
        print("5. Create GitHub repo and push")
        print("6. Deploy on Streamlit Cloud: https://share.streamlit.io")
        print("\n📖 See DEPLOYMENT.md for detailed instructions")
    else:
        print("❌ SOME CHECKS FAILED! Please fix the issues above.")
        print("\n📝 Common fixes:")
        print("- Run 'python main.py' to train the model")
        print("- Ensure all source files are present")
        print("- Check file paths are correct")
    print("="*70)
    
    return 0 if all_good else 1


if __name__ == "__main__":
    sys.exit(main())
