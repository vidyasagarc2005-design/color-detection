# 🎨 AI Color Detection Dashboard

A Python desktop application that detects and identifies colors from an image in real-time. Simply double-click anywhere on the color spectrum image, and the app instantly tells you the **color name**, **RGB values**, and **HEX code** — powered by a dataset of **865+ named colors**.

![Python](https://img.shields.io/badge/Python-3.7%2B-blue?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![Pandas](https://img.shields.io/badge/Data-Pandas-purple?logo=pandas)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- 🖱️ **Interactive Color Picking** — Double-click on any pixel of the color spectrum image to detect its color.
- 🏷️ **Color Name Identification** — Matches the clicked color to the closest named color from a dataset of **865+ colors**.
- 🎯 **RGB & HEX Display** — Shows the exact RGB values and HEX code of the selected color.
- 🖌️ **Dynamic Result Panel** — The result bar changes its background to the detected color for a visual preview.
- 🌗 **Smart Text Contrast** — Automatically switches between dark/light text for readability based on background brightness.

---

## 📸 How It Works

1. Launch the app — a color spectrum image loads in the window.
2. **Double-click** anywhere on the image.
3. The top panel updates to show:
   - The **closest color name** (e.g., *"Cerulean Blue"*)
   - **RGB values** (e.g., `R=42 G=82 B=190`)
   - **HEX code** (e.g., `#2a52be`)
4. The panel background changes to the detected color.

---

## 🛠️ Tech Stack

| Component         | Technology                     |
| ----------------- | ------------------------------ |
| Language          | Python 3.7+                    |
| GUI Framework     | Tkinter                        |
| Image Processing  | Pillow (PIL)                   |
| Data Handling     | Pandas                         |
| Color Dataset     | `colors.csv` (865+ entries)    |

---

## 📂 Project Structure

```
Color Detection/
├── app_color.py          # Main application script
├── colors.csv            # Dataset with 865+ named colors (name, hex, RGB)
├── color_spectrum.jpg    # Color spectrum image for pixel picking
└── README.md             # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.7+** installed on your system
- `pip` package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/vidyasagarc2005-design/color-detection.git
   cd color-detection
   ```

2. **Install dependencies**
   ```bash
   pip install pandas pillow
   ```

3. **Run the application**
   ```bash
   python app_color.py
   ```

---

## 📊 Color Dataset

The `colors.csv` file contains **865+ color entries**, each with:

| Field        | Description                          |
| ------------ | ------------------------------------ |
| `color`      | Identifier key (e.g., `cerulean`)    |
| `color_name` | Human-readable name (e.g., *Cerulean*) |
| `hex`        | HEX code (e.g., `#007ba7`)          |
| `r`          | Red channel (0–255)                  |
| `g`          | Green channel (0–255)               |
| `b`          | Blue channel (0–255)                |

Color matching uses the **Manhattan distance** formula to find the closest named color to the clicked pixel.

---

## 🧠 Algorithm

The color detection uses a simple but effective **nearest-neighbor** approach:

```
distance = |R₁ - R₂| + |G₁ - G₂| + |B₁ - B₂|
```

The app iterates through all 865+ colors in the dataset and returns the one with the **minimum distance** to the selected pixel's RGB values.

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Vidyasagar C**

- GitHub: [@vidyasagarc2005-design](https://github.com/vidyasagarc2005-design)

---

<p align="center">
  Made with ❤️ using Python & Tkinter
</p>
