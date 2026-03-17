# Secure Hybrid Password Generator 🛡️

A Python-based security tool that generates high-entropy passwords using cryptographically secure methods. Supports both CLI flags and interactive prompts.

## Key Features
- **Hybrid Input:** Use command-line arguments for speed or interactive mode for ease of use.
- **Entropy Meter:** Calculates the mathematical strength of the password in bits.
- **Security First:** Uses the `secrets` module instead of `random` for CSPRNG (Cryptographically Secure Pseudo-Random Number Generation).

## Why 'secrets' over 'random'?
I chose the `secrets` module because Python's standard `random` module is designed for modeling and simulation, not security. Its numbers are predictable if you know the seed. The `secrets` module is specifically designed to be cryptographically secure, making it resistant to brute-force prediction.

## Installation & Usage
1. Clone the repo: `git clone https://github.com/KDINESH1412/Pyhton-password-generator.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run it: 
   - Interactive: `python main.py`
   - CLI: `python main.py -l 20 -d -s`