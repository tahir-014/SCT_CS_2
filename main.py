import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
import os

# ---------- Multi-Layer Encryption ----------
def encrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")
    arr = np.array(img, dtype=np.uint16)

    # Step 1: Mathematical shift
    arr = (arr + key) % 256

    # Step 2: Pixel swapping (horizontal + vertical)
    arr = np.flip(arr, axis=1)   # left-right flip
    arr = np.flip(arr, axis=0)   # top-bottom flip

    # Step 3: XOR with key
    arr = np.bitwise_xor(arr, key)

    encrypted_img = Image.fromarray(arr.astype(np.uint8))
    encrypted_img.save(output_path)
    return output_path

def decrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")
    arr = np.array(img, dtype=np.uint16)

    # Reverse Step 3: XOR with key
    arr = np.bitwise_xor(arr, key)

    # Reverse Step 2: Pixel swapping (reverse order)
    arr = np.flip(arr, axis=0)   # undo top-bottom flip
    arr = np.flip(arr, axis=1)   # undo left-right flip

    # Reverse Step 1: Mathematical shift
    arr = (arr - key) % 256

    decrypted_img = Image.fromarray(arr.astype(np.uint8))
    decrypted_img.save(output_path)
    return output_path

# ---------- Tkinter UI ----------
class ImageEncryptorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Image Encryption Tool - Task 2")
        self.root.geometry("550x550")
        self.root.config(bg="#1e1e2f")

        self.file_path = None

        tk.Label(root, text="🔒 Advanced Image Encryption Tool (Task 2)",
                 font=("Arial", 16, "bold"), bg="#1e1e2f", fg="white").pack(pady=10)

        self.upload_btn = tk.Button(root, text="📂 Upload Image",
                                    command=self.upload_image, bg="#4CAF50", fg="white", width=25)
        self.upload_btn.pack(pady=10)

        tk.Label(root, text="Enter Key (Number):", bg="#1e1e2f", fg="white").pack(pady=5)
        self.key_entry = tk.Entry(root, width=20)
        self.key_entry.pack(pady=5)

        self.encrypt_btn = tk.Button(root, text="🔐 Encrypt", command=self.encrypt,
                                     bg="#2196F3", fg="white", width=25)
        self.encrypt_btn.pack(pady=10)

        self.decrypt_btn = tk.Button(root, text="🔓 Decrypt", command=self.decrypt,
                                     bg="#FF5722", fg="white", width=25)
        self.decrypt_btn.pack(pady=10)

        self.preview_label = tk.Label(root, bg="#1e1e2f")
        self.preview_label.pack(pady=15)

    def upload_image(self):
        self.file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
        if self.file_path:
            img = Image.open(self.file_path)
            img.thumbnail((200, 200))
            img_tk = ImageTk.PhotoImage(img)
            self.preview_label.config(image=img_tk)
            self.preview_label.image = img_tk

    def encrypt(self):
        if not self.file_path:
            messagebox.showerror("Error", "Please upload an image first!")
            return
        try:
            key = int(self.key_entry.get())
            output_path = os.path.join(os.getcwd(), "encrypted.png")
            encrypt_image(self.file_path, output_path, key)
            messagebox.showinfo("Success", f"Image encrypted with multi-layer security!\nSaved at:\n{output_path}")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid numeric key!")

    def decrypt(self):
        if not self.file_path:
            messagebox.showerror("Error", "Please upload an image first!")
            return
        try:
            key = int(self.key_entry.get())
            output_path = os.path.join(os.getcwd(), "decrypted.png")
            decrypt_image(self.file_path, output_path, key)
            messagebox.showinfo("Success", f"Image decrypted successfully!\nSaved at:\n{output_path}")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid numeric key!")

# ---------- Run App ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageEncryptorApp(root)
    root.mainloop()
