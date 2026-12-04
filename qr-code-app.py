#!/usr/bin/env python3
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

import cv2
import qrcode
from PIL import Image, ImageTk


class QRCodeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Generator & Reader")
        self.root.geometry("400x550")

        self.label = tk.Label(
            root, text="QR Code Generator & Reader", font=("Arial", 14)
        )
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=5)

        self.generate_button = tk.Button(
            root, text="Generate QR Code", command=self.generate_qr
        )
        self.generate_button.pack(pady=5)

        self.save_button = tk.Button(root, text="Save QR Code", command=self.save_qr)
        self.save_button.pack(pady=5)
        self.save_button.pack_forget()  # Esconde o botão até o QR ser gerado

        self.camera_button = tk.Button(
            root, text="Read QR Code from Camera", command=self.read_qr_from_camera
        )
        self.camera_button.pack(pady=5)

        self.scan_result_frame = tk.Frame(root)
        self.scan_result_var = tk.StringVar()
        self.scan_result_entry = tk.Entry(
            self.scan_result_frame, textvariable=self.scan_result_var,
            width=32, state="readonly"
        )
        self.scan_result_entry.pack(side=tk.LEFT, padx=(0, 4))
        self.copy_button = tk.Button(
            self.scan_result_frame, text="Copy", command=self.copy_scan_result
        )
        self.copy_button.pack(side=tk.LEFT)

        self.qr_label = tk.Label(root)
        self.qr_label.pack(pady=10)

        self.qr_image = None

    def generate_qr(self):
        data = self.entry.get()
        if not data:
            messagebox.showerror(
                "Error", "Please enter some text to generate a QR Code!"
            )
            return

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        try:
            qr.make(fit=True)
        except qrcode.exceptions.DataOverflowError:
            messagebox.showerror("Error", "Text is too long to fit in a QR Code!")
            return
        img = qr.make_image(fill="black", back_color="white")

        self.qr_image = img  # Armazena a imagem gerada

        img_tk = ImageTk.PhotoImage(img)
        self.qr_label.config(image=img_tk)
        self.qr_label.image = img_tk

        self.save_button.pack(pady=5)  # Mostra o botão "Save QR Code"

    def save_qr(self):
        if self.qr_image is None:
            messagebox.showerror("Error", "No QR Code to save!")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All Files", "*.*")],
        )

        if not file_path:
            return  # Usuário cancelou a ação

        self.qr_image.save(file_path)
        messagebox.showinfo("Success", f"QR Code saved as {file_path}")

    def show_scan_result(self, data):
        self.scan_result_var.set(data)
        self.scan_result_frame.pack(pady=5)
        self.root.clipboard_clear()
        self.root.clipboard_append(data)

    def copy_scan_result(self):
        data = self.scan_result_var.get()
        if data:
            self.root.clipboard_clear()
            self.root.clipboard_append(data)

    def read_qr_from_camera(self):
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Cannot open camera!")
            return

        detector = cv2.QRCodeDetector()

        cam_window = tk.Toplevel(self.root)
        cam_window.title("QR Code Scanner - Close window to exit")
        cam_label = tk.Label(cam_window)
        cam_label.pack()

        def close_camera():
            cap.release()
            cam_window.destroy()

        cam_window.protocol("WM_DELETE_WINDOW", close_camera)

        def update_frame():
            if not cam_window.winfo_exists():
                return

            ret, frame = cap.read()
            if not ret:
                close_camera()
                return

            data, bbox, _ = detector.detectAndDecode(frame)
            if bbox is not None and data:
                close_camera()
                self.show_scan_result(data)
                return

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame_rgb)
            img_tk = ImageTk.PhotoImage(img)
            cam_label.config(image=img_tk)
            cam_label.image = img_tk

            cam_window.after(30, update_frame)

        update_frame()


if __name__ == "__main__":
    root = tk.Tk()
    app = QRCodeApp(root)
    root.mainloop()
