import hashlib
import sys

def md5_hex(text):
    return hashlib.md5(text.encode("utf-8")).hexdigest()

def main():
    if len(sys.argv) != 2 or not sys.argv[1]:
        print("Usage: python src/md5_demo.py <your-own-lab-word>")
        return 2
    # Demonstrates hashing a supplied lab word; it does not attack external systems.
    print(f"MD5: {md5_hex(sys.argv[1])}")
    print("Use only self-generated sample hashes in your authorised offline exercise.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
