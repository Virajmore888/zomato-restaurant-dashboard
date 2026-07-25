# Contributing to Zomato Restaurant Analysis Dashboard

Thanks for taking the time to contribute. Whether it's a bug fix, a new chart, or a documentation tweak, contributions are welcome.

---

## 🛠️ How to Contribute

### 1. Fork and Clone
```bash
git clone https://github.com/YOUR-USERNAME/zomato-restaurant-dashboard.git
cd zomato-restaurant-dashboard
```

### 2. Set Up Your Environment
```bash
pip install -r requirements.txt
```

### 3. Run the App Locally
```bash
streamlit run zomato_dashboard.py
```
Make sure `zomato_subset.csv` stays in the same folder as `zomato_dashboard.py`.

### 4. Create a Branch
```bash
git checkout -b feature/your-feature-name
```

### 5. Make Your Changes
Keep changes focused. One feature or fix per branch makes review easier.

### 6. Test Your Changes
Before opening a pull request, run the app and confirm:
- The dashboard loads without errors
- All sidebar filters (Location, Online Order, Table Booking) still work
- All four charts render correctly
- The data table at the bottom still reflects the active filters

### 7. Commit and Push
```bash
git add .
git commit -m "Add: short description of your change"
git push origin feature/your-feature-name
```

### 8. Open a Pull Request
Describe what you changed and why. Screenshots are appreciated for any visual changes.

---

## 🐞 Reporting Bugs

Open an [Issue](https://github.com/Virajmore888/zomato-restaurant-dashboard/issues) and include:
- What you expected to happen
- What actually happened
- Steps to reproduce it
- Your Python and Streamlit version, if relevant

---

## 💡 Suggesting Features

Feature ideas are welcome. Some areas that could use expansion:
- Additional chart types (e.g. cost vs. rating scatter plot)
- Cuisine-level filtering, if cuisine data is added to the dataset
- Map-based visualization of restaurant locations
- Light/dark mode toggle

Open an Issue describing the idea before submitting a large pull request, so it can be discussed first.

---

## 🎨 Code Style

- Follow the existing style in `zomato_dashboard.py`: clear section headers with `# ====` comment blocks, and short inline comments explaining *why*, not just *what*.
- Keep the shared color constants (`COLOR_PRIMARY`, `COLOR_SECONDARY`, `COLOR_ACCENT`) consistent if adding new charts, instead of introducing new colors.
- Prefer `pandas` and `seaborn`/`matplotlib` idioms already used in the file over introducing new libraries, unless there's a strong reason.

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the same [MIT License](./LICENSE) that covers this project.
