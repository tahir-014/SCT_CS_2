
# 🖼️ Image Encryption Tool (Task 2 - Cyber Security Internship)

## 📌 Project Overview
This project is developed as part of **Task 2** of my Cyber Security Internship.  
The goal was to build a **simple image encryption tool using pixel manipulation**.

The tool supports:
- 🔄 **Swapping pixel values** (flipping left–right & top–bottom)
- ➕ **Mathematical operations** on pixels (`+ key % 256`)
- ⚡ **XOR encryption** for an additional layer of security
- 🖥️ **Graphical User Interface (GUI)** built with Tkinter for easy use

---

## 🚀 Features
✅ Upload any image (PNG, JPG, JPEG)  
✅ Enter a secret numeric key  
✅ Encrypt image using multiple operations  
✅ Decrypt back to original using the same key  
✅ Encrypted & decrypted images are **saved automatically** in the project folder  

---

## 📂 Repository Structure
```

SCT\_CS\_2/
│-- main.py         # Main program with Tkinter UI
│-- encrypted.png   # Sample output after encryption
│-- decrypted.png   # Sample output after decryption
│-- README.md       # Documentation

````

---

## 🛠️ Technologies Used
- **Python 3**
- **Tkinter** (for UI)
- **NumPy** (for pixel manipulation)
- **Pillow (PIL)** (for image handling)

---

## ⚙️ How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/tahir-014/SCT_CS_2.git
   cd SCT_CS_2
````

2. Install required dependencies:

   ```bash
   pip install pillow numpy
   ```

3. Run the program:

   ```bash
   python main.py
   ```

4. Use the GUI:

   * Upload an image
   * Enter a numeric key (e.g., `50`)
   * Click **Encrypt** → saves as `encrypted.png`
   * Click **Decrypt** → saves as `decrypted.png`

---


## 🧠 Learning Outcomes

* Understood **pixel-level image manipulation**.
* Implemented **encryption using flipping & math operations**.
* Added **XOR encryption** for extra security.
* Built a **user-friendly GUI** for real-world usage.

---

## 📌 Internship Info

* **Internship Track:** Cyber Security
* **Task Number:** 2
* **Repo Naming Convention:** `SCT_CS_2`

---

✨ Developed by **Tahir** 🤝 as part of Cyber Security Internship.

