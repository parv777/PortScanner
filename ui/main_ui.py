import tkinter as tk
import threading
from scanner.port_scanner import scan_port

# ---------------- SCAN FUNCTIONS ----------------

def run_scan(start, end):
    output.delete(1.0, tk.END)

    for port in range(start, end + 1):
        result = scan_port(port)
        output.insert(tk.END, result + "\n")
        output.see(tk.END)

        if "OPEN" in result:
            with open("logs/scan_results.txt", "a") as file:
                file.write(result + "\n")

def start_scan():
    try:
        start = int(start_port_entry.get())
        end = int(end_port_entry.get())
        thread = threading.Thread(target=run_scan, args=(start, end))
        thread.start()
    except:
        output.insert(tk.END, "❌ Invalid start or end port\n")

def search_port():
    try:
        port = int(search_port_entry.get())
        output.delete(1.0, tk.END)
        result = scan_port(port)
        output.insert(tk.END, result + "\n")
    except:
        output.insert(tk.END, "❌ Invalid port\n")

# ---------------- UI SETUP ----------------

window = tk.Tk()
window.title("Port Scanner")
window.geometry("550x550")
window.resizable(False, False)

# Title
title = tk.Label(
    window,
    text="Localhost Port Scanner",
    font=("Arial", 16, "bold")
)
title.pack(pady=15)

# -------- Scan Range Section --------
range_frame = tk.LabelFrame(window, text="Scan Port Range", padx=10, pady=10)
range_frame.pack(fill="x", padx=15, pady=5)

tk.Label(range_frame, text="Start Port").grid(row=0, column=0, padx=5, pady=5)
start_port_entry = tk.Entry(range_frame, width=10)
start_port_entry.grid(row=0, column=1, padx=5)

tk.Label(range_frame, text="End Port").grid(row=0, column=2, padx=5)
end_port_entry = tk.Entry(range_frame, width=10)
end_port_entry.grid(row=0, column=3, padx=5)

start_scan_btn = tk.Button(
    range_frame,
    text="Start Scan",
    width=15,
    command=start_scan
)
start_scan_btn.grid(row=0, column=4, padx=10)

# -------- Search Section --------
search_frame = tk.LabelFrame(window, text="Search Single Port", padx=10, pady=10)
search_frame.pack(fill="x", padx=15, pady=5)

tk.Label(search_frame, text="Port Number").grid(row=0, column=0, padx=5)
search_port_entry = tk.Entry(search_frame, width=15)
search_port_entry.grid(row=0, column=1, padx=5)

search_btn = tk.Button(
    search_frame,
    text="Search",
    width=15,
    command=search_port
)
search_btn.grid(row=0, column=2, padx=10)

# -------- Output Section --------
output_frame = tk.LabelFrame(window, text="Scan Output", padx=10, pady=10)
output_frame.pack(fill="both", expand=True, padx=15, pady=10)

output = tk.Text(output_frame, height=15)
output.pack(fill="both", expand=True)

window.mainloop()
