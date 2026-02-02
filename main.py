from core import MiniCrypt



# 1. Your original "me" list
me = [23458685094889984744]

# 2. Initialize the library
vault = MiniCrypt(seed_data=me)

# 3. Derive a key and do the math
key = vault.derive_private_key()
public_result = vault.modular_power(base=2, exponent=key, modulus=2**255-19)

print(f"Project 'MiniCrypt' is LIVE.")
print(f"Generated Key: {key}")
print(f"Public Exchange Value: {public_result}")

