"""
Model Setup Verification Script
Run this to check if your models are properly configured
"""
import os
import sys

def check_model_files():
    """Check if model files exist in the correct locations"""
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_dir = os.path.join(base_dir, 'model')
    
    print("="*60)
    print("🔍 HEARTH - Model Setup Verification")
    print("="*60)
    
    # Check T5 model
    t5_path = os.path.join(model_dir, 'flan-t5-checkpoint')
    t5_files = ['config.json', 'tokenizer_config.json']
    
    print("\n1. Checking Flan-T5 Model...")
    print(f"   Path: {t5_path}")
    
    if os.path.exists(t5_path):
        print("   ✅ Directory exists")
        files_in_dir = os.listdir(t5_path)
        
        # Check for essential files
        has_config = any('config.json' in f for f in files_in_dir)
        has_model = any('model.bin' in f or 'model.safetensors' in f for f in files_in_dir)
        has_tokenizer = any('tokenizer' in f for f in files_in_dir)
        
        if has_config:
            print("   ✅ config.json found")
        else:
            print("   ❌ config.json missing")
            
        if has_model:
            print("   ✅ Model weights found")
        else:
            print("   ❌ Model weights missing (need pytorch_model.bin or model.safetensors)")
            
        if has_tokenizer:
            print("   ✅ Tokenizer files found")
        else:
            print("   ❌ Tokenizer files missing")
            
        print(f"\n   Files in directory: {len(files_in_dir)}")
        if len(files_in_dir) <= 2:  # Only README.md
            print("   ⚠️  Looks empty - please copy your model files here!")
    else:
        print("   ❌ Directory not found")
    
    # Check DistilBERT model
    distilbert_path = os.path.join(model_dir, 'distilbert-classifier')
    
    print("\n2. Checking DistilBERT Classifier...")
    print(f"   Path: {distilbert_path}")
    
    if os.path.exists(distilbert_path):
        print("   ✅ Directory exists")
        files_in_dir = os.listdir(distilbert_path)
        
        has_config = any('config.json' in f for f in files_in_dir)
        has_model = any('model.bin' in f or 'model.safetensors' in f for f in files_in_dir)
        has_tokenizer = any('tokenizer' in f or 'vocab.txt' in f for f in files_in_dir)
        
        if has_config:
            print("   ✅ config.json found")
        else:
            print("   ❌ config.json missing")
            
        if has_model:
            print("   ✅ Model weights found")
        else:
            print("   ❌ Model weights missing")
            
        if has_tokenizer:
            print("   ✅ Tokenizer files found")
        else:
            print("   ❌ Tokenizer files missing")
            
        print(f"\n   Files in directory: {len(files_in_dir)}")
        if len(files_in_dir) <= 2:
            print("   ⚠️  Looks empty - please copy your model files here!")
    else:
        print("   ❌ Directory not found")
    
    # Check Python dependencies
    print("\n3. Checking Python Dependencies...")
    
    try:
        import transformers
        print(f"   ✅ transformers {transformers.__version__}")
    except ImportError:
        print("   ❌ transformers not installed")
    
    try:
        import torch
        print(f"   ✅ torch {torch.__version__}")
        if torch.cuda.is_available():
            print("   ✅ CUDA available - will use GPU")
        else:
            print("   ℹ️  CUDA not available - will use CPU")
    except ImportError:
        print("   ❌ torch not installed")
    
    try:
        import sentencepiece
        print(f"   ✅ sentencepiece installed")
    except ImportError:
        print("   ❌ sentencepiece not installed")
    
    try:
        import accelerate
        print(f"   ✅ accelerate installed")
    except ImportError:
        print("   ❌ accelerate not installed")
    
    # Final recommendation
    print("\n" + "="*60)
    print("📝 Recommendations:")
    print("="*60)
    
    t5_ready = os.path.exists(t5_path) and len(os.listdir(t5_path)) > 2
    distilbert_ready = os.path.exists(distilbert_path) and len(os.listdir(distilbert_path)) > 2
    
    if t5_ready and distilbert_ready:
        print("✅ Both models appear to be in place!")
        print("   Next step: Start Django server with 'python manage.py runserver'")
    else:
        print("⚠️  Models not fully set up yet")
        print("\nTo complete setup:")
        if not t5_ready:
            print("1. Copy Flan-T5 checkpoint files to:")
            print(f"   {t5_path}")
        if not distilbert_ready:
            print("2. Copy DistilBERT classifier files to:")
            print(f"   {distilbert_path}")
        print("\nSee MODEL_QUICK_START.md for detailed instructions")
    
    print("="*60 + "\n")


if __name__ == '__main__':
    check_model_files()
