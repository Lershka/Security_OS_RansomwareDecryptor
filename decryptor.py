import os
import sys
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import argparse

SECRET_KEY = "jndlasf074hr"
IV = bytes(16)
ENCRYPTED_EXTENSIONS = [".encrypted", ".enc"]

class RansomwareDecryptor:
    def __init__(self, key=None, iv=None):
        original_key = key if key else SECRET_KEY
        original_iv = iv if iv else IV
        
        if isinstance(original_key, str):
            key_bytes = original_key.encode("UTF-8")
        else:
            key_bytes = original_key
        self.key = hashlib.sha256(key_bytes).digest()
        
        if original_iv is None:
            self.iv = bytes(16)
        elif isinstance(original_iv, bytes) and len(original_iv) == 16:
            self.iv = original_iv
        else:
            self.iv = bytes(16)
    
    def decrypt_file(self, input_path, output_path=None):
        if output_path is None:
            for ext in ENCRYPTED_EXTENSIONS:
                if input_path.endswith(ext):
                    output_path = input_path[:-len(ext)]
                    break
            if output_path is None:
                output_path = input_path + ".decrypted"
        
        with open(input_path, 'rb') as f:
            encrypted_data = f.read()
        
        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        decrypted_padded = cipher.decrypt(encrypted_data)
        decrypted_data = unpad(decrypted_padded, AES.block_size)
        
        with open(output_path, 'wb') as f:
            f.write(decrypted_data)
        
        print(f"[+] Файл расшифрован: {input_path} -> {output_path}")
        return output_path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-f', '--file', required=True, help='Файл для дешифрования')
    parser.add_argument('-o', '--output', help='Выходной файл')
    
    args = parser.parse_args()
    
    decryptor = RansomwareDecryptor()
    decryptor.decrypt_file(args.file, args.output)

if __name__ == "__main__":
    main()
