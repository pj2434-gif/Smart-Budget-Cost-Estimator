# Smart Budget & Cost Estimator

A modular command-line interface (CLI) tool written in Python that automates the geometric and financial estimation process for physical spaces or construction setups. Users can input specific spatial dimensions, choose from a selection of raw materials, and instantly receive surface area calculations, total structural volume, and an itemized cost breakdown. I choose this project particularly because I wanted a simple, yet effective, way to showcase and apply my usage in python.

---

## 🚀 Features

- **Geometric Analysis:** Dynamically calculates floor area, total surface area (floor + 4 walls), and enclosed volume based on user-defined length, width, and height.
- **Dynamic Cost Calculation:** Correlates structural surface areas with an internal matrix of raw material market rates (Wood, Steel, Glass, Concrete).
- **Persistent Data Storage:** Automatically logs every estimation with a precise timestamp to a local JSON database file (`estimates.json`).
- **Data Recovery:** Reads, parses, and formats previously saved estimates directly within the terminal for quick historical comparisons.
- **Robust Input Handling:** Built-in validation loops to ensure smooth execution and error-free user selections.

---

## 🛠️ Tech Stack & Concepts Demonstrated

- **Language:** Python 3
- **File I/O:** Reading and writing structural data persistently via Python's native `json` library.
- **Data Collections:** Leveraging Python dictionaries to map key-value properties for materials and nested estimate tracking.
- **Error Handling:** Implementing `try-except` blocks to prevent program crashes during missing file states (e.g., initial boot when `estimates.json` does not exist).
- **Modularity:** Structured utilizing functional programming practices and an explicit entry point check (`if __name__ == "__main__":`).

---



