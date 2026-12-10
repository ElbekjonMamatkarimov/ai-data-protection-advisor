# AI Data Protection Advisor

A local learning and decision-support tool for choosing between hashing, encryption, encoding, and password hashing.

## What it does

- Hashes text and files with standard algorithms such as SHA-256, SHA-512, SHA-3, and BLAKE2.
- Verifies a suspected input against a supplied digest.
- Gives explainable recommendations for integrity, passwords, and confidentiality tasks.
- Explicitly refuses the false idea that a hash can be decrypted or reversed.

This project does not invent cryptography or implement home-made encryption. For real confidentiality, use an audited authenticated-encryption library and protect the key. For passwords, prefer Argon2id, scrypt, or bcrypt rather than a fast general-purpose hash.

## Run

```bash
python3 ai_data_protection_advisor.py hash 'hello' --algorithm sha256
python3 ai_data_protection_advisor.py verify 'hello' <digest> --algorithm sha256
python3 ai_data_protection_advisor.py file sample.txt
python3 ai_data_protection_advisor.py advise 'I need to protect customer secrets'
```

Standard library only. MIT licensed.
