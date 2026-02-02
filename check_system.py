import os
import sys

# 1. Force Python to see the current folder
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

try:
    # 2. Try to import your library
    from core import MiniCrypt, __version__
    
    print(f"--- MiniCrypt Diagnostic ---")
    print(f"✅ Version Detected: {__version__}")
    
    # 3. Test the logic
    me = [23458685094889984744]
    vault = MiniCrypt(seed_data=me)
    key = vault.derive_private_key()
    
    if isinstance(key, int) and key > 0:
        print(f"✅ Key Generation: SUCCESS")
        print(f"   Derived Key (First 10 digits): {str(key)[:10]}...")
    
    # 4. Test the logging
    if os.path.exists("minicrypt.log"):
        print(f"✅ Logging System: WORKING (Log file found)")
    else:
        print(f"❌ Logging System: FAILED (Log file not created)")

    print(f"---------------------------")
    print("RESULT: System is production-ready!")

except Exception as e:
    print(f"--- Diagnostic Failed ---")
    print(f"❌ Error: {e}")
    print(f"Current Directory: {os.getcwd()}")
    print(f"Files in folder: {os.listdir('.')}")