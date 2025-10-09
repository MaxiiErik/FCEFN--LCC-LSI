import hashlib

# Given hash
target_hash = "B281BC2C616CB3C3A097215FDC9397AE87E6E06B156CC34E656BE7A1A9CE8839"

# Common passwords list
common_passwords = [
    "password", "123456", "123456789", "12345678", "12345",
    "1234567", "1234", "admin", "admin123", "qwerty",
    "letmein", "welcome", "monkey", "abc123", "123123",
    "password1", "111111", "123", "1q2w3e4r", "123321","102",
]

# Hash functions to test
hash_functions = {
    "MD5": hashlib.md5,
    "SHA-1": hashlib.sha1,
    "SHA-256": hashlib.sha256
}

# Check for matching passwords using different hash functions
for password in common_passwords:
    for name, func in hash_functions.items():
        hashed_password = func(password.encode()).hexdigest().upper()
        if hashed_password == target_hash:
            print(f"Matching password found using {name}: {password}")
            break
    else:
        continue
    break
else:
    print("No matching password found.")
