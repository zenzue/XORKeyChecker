# **XORKeyChecker**

### **Smart XOR Key Recovery Tool for CTF & Malware Analysis**

Author: **Aung Myat Thu (w01f)**
Version: **2025**

---

## ** Overview**

`XORKeyChecker` is a lightweight but powerful script designed to **recover XOR encryption keys** from ciphertext when:

* You know (or suspect) a **partial plaintext** (e.g., `"C2="`, `"FLAG"`, `"PDF"`).
* The XOR key is **short and repeating** (e.g., length 4).
* You want automated ranking of likely decryptions using **semantic scoring**.

Originally built for advanced **CTF challenges**, **malware config extraction**, and **PDF embedded payload analysis**, this tool helps reveal hidden C2 configs, flags, or structured strings.

---

## ** Features**

* **Partial Known-Plaintext Attack**

  * Only one keyword is needed (default: `"C2="`)
* **Brute-force missing key bytes**
* **Semantic scoring algorithm**:

  * Printable ASCII detection
  * Alphanumeric biasing
  * Symbol reward (`=._:/-{}`)
  * Keyword detection (`C2=`, `FLAG`, `ctf`, `2025`, `PDF`, `VM`)
* **Automatic ranking of best candidates**
* **Works on any XOR-encrypted hex blob**
* **Useful for CTF, RE, malware, config extraction**

---

## ** Example Usage**

### **Basic Use**

```
python xorkeychecker.py <HEX>
```

### **Specify Key Length**

```
python xorkeychecker.py <HEX> 4
```

### **Specify Known Plaintext**

```
python xorkeychecker.py <HEX> 4 FLAG
```

---

## **🛠 Example Output**

```
[i] Partial key (None = unknown): [55, 165, 92, None]
[i] Unknown key positions: [3]

=== TOP CANDIDATES ===
------------------------------------------------------------
[+] Semantic Score: 324
[+] Key: 37a55c10 (37 a5 5c 10)
[+] Plaintext Preview:
C2=c2.novactf2025.local:443
FLAG=PDF_MULTI_LAYER_VM_C2_2025
```

---

## ** Script (xorkeychecker.py)**

````markdown
```python
<your full script here – exactly as provided>
```
````

---

## ** How It Works**

### **1. XOR Key Derivation**

For each byte of known plaintext:

```
key[i % key_len] = ciphertext[i] ^ known_plaintext[i]
```

Unknown positions are brute-forced.

---

### **2. Semantic Scoring Engine**

Weights plaintexts using:

| Feature                        | Reward            |
| ------------------------------ | ----------------- |
| Printable ASCII                | +1 each           |
| Alphanumeric                   | +2 each           |
| Config symbols (`=._:/-{}`)    | +3 per occurrence |
| Keywords (`C2=`, `FLAG`, etc.) | +20 each          |

This allows the tool to **auto-detect the best candidate** even when the keyword guess is partial.

---

## ** Ideal Use Cases**

✔ XOR-based malware config extraction
✔ Embedded payload decoding (PDF, DOCM, PE)
✔ CTF reversing challenges
✔ Cracking simple obfuscators
✔ Digital forensics investigations

---

## ** Project Structure**

```
XORKeyChecker/
│── xorkeychecker.py
│── README.md
└── examples/
```

---

## ** Author**

**Aung Myat Thu (w01f)**
Cybersecurity • Malware Analysis • CTF Builder
Myanmar / Thailand

---

## **⚠ Disclaimer**

This tool is intended **ONLY for CTF, research, and educational malware analysis**.
Do **NOT** use it on systems without permission.