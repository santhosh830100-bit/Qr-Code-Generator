import qrcode
from tkinter import *
from tkinter import messagebox

# Function to generate QR
def generate_qr():
    data = entry.get()

    if data == "":
        messagebox.showerror("Error", "Please enter some text or link")
        return

    qr = qrcode.QRCode(
        version=15,
        box_size=10,
        border=5
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save("gui_qrcode.png")

    messagebox.showinfo("Success", "QR Code generated as gui_qrcode.png")


# Create window
window = Tk()
window.title("QR Code Generator")
window.geometry("400x200")
window.resizable(False, False)

# Heading
Label(window, text="QR Code Generator", font=("Arial", 16, "bold")).pack(pady=10)

# Input field
Label(window, text="Enter Text or Link:").pack()
entry = Entry(window, width=45)
entry.pack(pady=5)

# Button
Button(window, text="Generate QR Code", command=generate_qr).pack(pady=15)

# Run window
window.mainloop()
