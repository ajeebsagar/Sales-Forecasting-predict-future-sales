"""
Model Compression Script
Reduces model file size for GitHub deployment
"""

import joblib
import os


def compress_model(input_path='models/best_model.pkl', 
                   output_path='models/best_model_compressed.pkl',
                   compress_level=9):
    """
    Compress model file for deployment
    
    Args:
        input_path: Path to original model
        output_path: Path to save compressed model
        compress_level: Compression level (0-9, higher = smaller but slower)
    """
    
    if not os.path.exists(input_path):
        print(f"❌ Model not found at {input_path}")
        print("   Run 'python main.py' first to train the model")
        return False
    
    print("🔄 Loading model...")
    model = joblib.load(input_path)
    
    original_size = os.path.getsize(input_path) / (1024 * 1024)
    print(f"📦 Original size: {original_size:.1f} MB")
    
    print(f"🗜️  Compressing model (level {compress_level})...")
    joblib.dump(model, output_path, compress=compress_level)
    
    compressed_size = os.path.getsize(output_path) / (1024 * 1024)
    reduction = ((original_size - compressed_size) / original_size) * 100
    
    print(f"✅ Compressed size: {compressed_size:.1f} MB")
    print(f"📉 Size reduction: {reduction:.1f}%")
    
    if compressed_size > 100:
        print("\n⚠️  WARNING: File still > 100MB!")
        print("   Consider these options:")
        print("   1. Use Git LFS: git lfs track '*.pkl'")
        print("   2. Upload to external storage (Google Drive, S3)")
        print("   3. Use a simpler model with fewer trees")
        print("   4. Reduce n_estimators in train_model.py")
    else:
        print("\n✅ Model is ready for GitHub deployment!")
        print(f"   Replace {input_path} with {output_path}")
    
    return True


def main():
    """Run compression"""
    print("="*70)
    print("🗜️  MODEL COMPRESSION FOR DEPLOYMENT")
    print("="*70)
    print()
    
    success = compress_model()
    
    if success:
        print("\n" + "="*70)
        print("📝 Next Steps:")
        print("="*70)
        print("1. Test compressed model:")
        print("   python -c \"import joblib; m=joblib.load('models/best_model_compressed.pkl'); print('✅ Model loads OK')\"")
        print()
        print("2. Replace original with compressed:")
        print("   mv models/best_model_compressed.pkl models/best_model.pkl")
        print()
        print("3. Continue with deployment:")
        print("   python prepare_deployment.py")
        print("="*70)


if __name__ == "__main__":
    main()
