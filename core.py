import hashlib
import secrets
import logging
from typing import List, Optional

# Configure logging to save to a file
logging.basicConfig(
    filename='minicrypt.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


# --- VERSIONING ---
__version__ = "1.1.0" 

# Configure logging
logging.basicConfig(
    filename='minicrypt.log',
    level=logging.INFO,
    format='%(asctime)s - VERSION %(message)s' # Added version to format
)

class MiniCrypt:
    def __init__(self, seed_data: Optional[List[int]] = None):
        if seed_data and isinstance(seed_data, list):
            self._seed = str(seed_data[0]).encode()
            logging.info("MiniCrypt initialized with user-provided seed.")
        else:
            self._seed = secrets.token_bytes(32)
            logging.info("MiniCrypt initialized with random system entropy.")

    def derive_private_key(self) -> int:
        """Converts the seed into a massive 256-bit integer."""
        hash_digest = hashlib.sha256(self._seed).hexdigest()
        key = int(hash_digest, 16)
        # Log that a key was created (but NEVER log the key itself!)
        logging.info("New private key derived successfully.")
        return key

    @staticmethod
    def modular_power(base: int, exponent: int, modulus: int) -> int:
        """Safe version of (base^exponent) % modulus."""
        if modulus == 0:
            logging.error("Modular power failed: Modulus is zero.")
            raise ZeroDivisionError("Modulus cannot be zero.")
        
        result = pow(base, exponent, modulus)
        logging.info(f"Modular power calculation completed.")
        return result