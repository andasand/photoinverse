# 📷 photoinverse

**photoinverse** is a simple Python script that generates a visual reflection of an image — by placing the original image and its horizontally flipped version side by side. The result creates the illusion that the image is "looking at itself".

---

## 🧰 Features

- Loads an image from your computer
- Creates a horizontally flipped copy
- Combines both images into one composite
- Displays the combined image
- Saves the result as a new image file

---

## 🚀 How to Use

### 1. Clone the repository

```bash
git clone https://github.com/andasand/photoinverse.git
cd photoinverse
```

### 2. Set up a virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Place your image file

Save the image you want to use (e.g. `myphoto.jpg`) in the project folder.

### 5. Run the script

Edit the `img_path` in `photoinverse.py` to point to your image file.

Then run:

```bash
python photoinverse.py
```

The combined image will be:

- Displayed in your default image viewer
- Saved to your `Downloads` folder (or any path you specify)

## 📆 Requirements

- Python 3.x
- `Pillow` for image processing

You can install the requirements manually with:

```bash
pip install pillow
```

---

## 📝 License

MIT License — feel free to use, modify, or share this project.

---

## 🙏 Credits

Built by [Anand Sandhinti](https://github.com/andasand) for creative self-reflection through simple image manipulation.  Big shoutout to ChatGPT!  ![maharajji_self_reflection](https://github.com/user-attachments/assets/5092031e-d9f9-4049-8019-d1d9ea523e52)



## Capstone-style project documentation

See the [capstone dossier](docs/capstone/README.md) for the project question, evidence, requirements, architecture diagram, ethical and sustainability considerations, illustrative code, evaluation plan and reflection. This is a documentation framework; it does not imply course approval or validated deployment.
