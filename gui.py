import tkinter as tk
from tkinter import ttk, messagebox
from weather_service import WeatherService
from io import BytesIO
import threading

# Try importing Pillow for better image support
try:
    from PIL import Image, ImageTk
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Forecast App Pro")
        self.root.geometry("600x700")
        self.root.resizable(False, False)

        self.service = WeatherService()
        
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure Colors
        self.bg_color = "#f0f0f0"
        self.root.configure(bg=self.bg_color)
        
        self.create_widgets()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#333")
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(header_frame, text="Weather Pro", font=("Helvetica", 24, "bold"), fg="white", bg="#333", pady=10)
        title_label.pack()

        # Search Area
        search_frame = tk.Frame(self.root, bg=self.bg_color, pady=20)
        search_frame.pack(fill=tk.X, padx=20)

        self.city_entry = ttk.Entry(search_frame, font=("Helvetica", 14), width=30)
        self.city_entry.pack(side=tk.LEFT, padx=(0, 10))
        self.city_entry.bind('<Return>', lambda event: self.fetch_weather())

        search_btn = ttk.Button(search_frame, text="Search City", command=self.fetch_weather)
        search_btn.pack(side=tk.LEFT)

        # Main Weather Display
        self.weather_frame = tk.Frame(self.root, bg="white", bd=1, relief=tk.SOLID)
        self.weather_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Initial State
        self.info_label = tk.Label(self.weather_frame, text="Enter a city to see the weather.", font=("Helvetica", 14), bg="white", fg="#666")
        self.info_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Dynamic Content (Hidden initially)
        self.city_label = tk.Label(self.weather_frame, text="", font=("Helvetica", 28, "bold"), bg="white")
        self.icon_label = tk.Label(self.weather_frame, bg="white")
        self.temp_label = tk.Label(self.weather_frame, text="", font=("Helvetica", 48), bg="white", fg="#ff5722")
        self.desc_label = tk.Label(self.weather_frame, text="", font=("Helvetica", 16, "italic"), bg="white", fg="#555")
        
        self.details_frame = tk.Frame(self.weather_frame, bg="#f9f9f9", pady=15)
        self.humidity_label = tk.Label(self.details_frame, text="Humidity: --%", font=("Helvetica", 12), bg="#f9f9f9")
        self.wind_label = tk.Label(self.details_frame, text="Wind: -- km/h", font=("Helvetica", 12), bg="#f9f9f9")
        
        # History Section
        history_frame = tk.Frame(self.root, bg=self.bg_color, pady=10)
        history_frame.pack(fill=tk.X, padx=20)
        
        tk.Label(history_frame, text="Recent History", font=("Helvetica", 12, "bold"), bg=self.bg_color).pack(anchor=tk.W)
        
        # Treeview for history
        columns = ("Date", "City", "Temp", "Desc")
        self.history_tree = ttk.Treeview(history_frame, columns=columns, show="headings", height=8)
        self.history_tree.heading("Date", text="Date")
        self.history_tree.heading("City", text="City")
        self.history_tree.heading("Temp", text="Temp (C)")
        self.history_tree.heading("Desc", text="Description")
        
        self.history_tree.column("Date", width=120)
        self.history_tree.column("City", width=100)
        self.history_tree.column("Temp", width=80)
        self.history_tree.column("Desc", width=150)
        
        self.history_tree.pack(fill=tk.X)
        
        # Load initial history
        self.load_history()

    def fetch_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return

        # Disable button to prevent spam
        # Run in thread to not freeze UI
        threading.Thread(target=self._fetch_weather_thread, args=(city,), daemon=True).start()

    def _fetch_weather_thread(self, city):
        result = self.service.get_weather(city)
        
        # Update UI in main thread
        self.root.after(0, self.update_weather_ui, result)

    def update_weather_ui(self, data):
        if "error" in data:
            messagebox.showerror("Error", data["error"])
            return

        # Clear initial placeholder
        self.info_label.place_forget()
        
        # Update Labels
        self.city_label.config(text=f"{data['city']}, {data['country']}")
        self.city_label.pack(pady=(20, 10))
        
        # Icon
        if HAS_PILLOW:
            icon_data = self.service.get_icon_data(data['icon_code'])
            if icon_data:
                image = Image.open(BytesIO(icon_data))
                photo = ImageTk.PhotoImage(image)
                self.icon_label.config(image=photo)
                self.icon_label.image = photo # Keep reference
                self.icon_label.pack()
        
        self.temp_label.config(text=f"{data['temp']}°")
        self.temp_label.pack(pady=5)
        
        self.desc_label.config(text=data['description'])
        self.desc_label.pack(pady=(0, 20))
        
        # Details
        self.humidity_label.config(text=f"Humidity: {data['humidity']}%")
        self.humidity_label.pack(side=tk.LEFT, expand=True)
        self.wind_label.config(text=f"Wind: {data['wind_speed']} m/s") # API returns m/s by default for metric
        self.wind_label.pack(side=tk.LEFT, expand=True)
        self.details_frame.pack(fill=tk.X)
        
        # Save and Reload History
        self.service.save_to_history(data)
        self.load_history()

    def load_history(self):
        # Clear current items
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
            
        df = self.service.get_history()
        if not df.empty:
            # Show last 10 entries, reversed
            for index, row in df.tail(10).iloc[::-1].iterrows():
                self.history_tree.insert("", "end", values=(row["Date & Time"], row["City Name"], row["Temperature (°C)"], row["Weather Description"]))

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
