# 💧 Water Refilling Station Management System (Android, offline) — Free Capstone / Thesis Reference

A complete, working **Water Refilling Station Management app** for Android: walk-in and delivery orders, delivery status, paid and unpaid orders, tracking of station gallons lent to customers, customer balances, expenses, and sales, gallons and net income reports.
Comes with a **Chapter 1–5 documentation template**, ERD, DFD, flowchart, and user manual.
Free to use as a **reference or starting point** for your capstone or thesis project.

<p align="center">
  <img src="docs/demo.gif" alt="Water Refilling Station demo" width="300">
</p>

## ⬇️ Download

- **Install on a phone:** get the latest `WaterRefillingStation.apk` from [Releases](../../releases/latest) and tap it on an Android phone (Android 5.0+). Allow "Install unknown apps" if asked.
- **Code and documents:** click the green **Code** button → **Download ZIP**, then extract it.

Open the app, tap the ⚙️ gear icon → **Load sample data** to see it with realistic records.

## ✨ Features

| Module | What it does |
|---|---|
| Home Dashboard | The dashboard shows gallons sold and sales today, deliveries to do, the unpaid total, and how many station gallons are still with customers. |
| New Order | The staff chooses the customer, walk-in or delivery, and the items. The app computes the total and records gallons lent, empties returned and the amount paid. |
| Order Details | Each order shows its items, payment and delivery status, with buttons to mark it delivered or paid, or to cancel it. |
| Orders List | Orders can be filtered by To deliver, Unpaid, Today and Cancelled, and searched by name or address. |
| Customers | Each customer shows the number of orders, gallons held and unpaid balance. |
| Customer Details | The customer page has the balance, gallons held, notes, order history, and buttons for a new order, payment and gallon return. |
| Reports | Reports show sales, collections, gallons sold, deliveries, expenses and net income for the chosen period, with daily sales, products, unpaid, gallons out and expenses, and CSV export. |
| Gallons Out | This report lists the customers who still hold station gallons, so they can be collected. |
| ⚙️ Settings | Business name, backup and restore (share to Messenger or Gmail), sample data for your demo |

Works **fully offline**: every record is saved on the phone. No account, no internet, no server to set up for your defense.

## 📱 Screenshots

<p>
  <img src="screenshots/01-home.png" width="180">
  <img src="screenshots/02-new-order.png" width="180">
  <img src="screenshots/03-order-saved.png" width="180">
  <img src="screenshots/04-orders.png" width="180">
  <img src="screenshots/05-customers.png" width="180">
  <img src="screenshots/06-customer.png" width="180">
  <img src="screenshots/07-reports.png" width="180">
  <img src="screenshots/08-gallons-out.png" width="180">
</p>

## 🛠️ How it is built

| Part | File |
|---|---|
| The whole app (screens, logic, reports) | `app/src/main/assets/index.html` (HTML, CSS, JavaScript) |
| Android shell (WebView, share, back button) | `app/src/main/java/ph/freethesis/waterstation/MainActivity.java` |
| Automatic APK build | `.github/workflows/build-apk.yml` (GitHub Actions) |
| Automated tests | `tests/test_app.py` and `tests/flows.py` (Playwright) |

**Try it on a computer:** open `app/src/main/assets/index.html` in Chrome, press F12, then turn on the device toolbar to see it as a phone.

**Build the APK yourself:** fork the repo; every push to `main` builds the APK in the **Actions** tab and publishes it under **Releases**. Or open the folder in Android Studio and press Run.

## 📁 What's inside

```
app/                     Android project (the app is app/src/main/assets/index.html)
documentation/
  Chapter-1-to-5-Template.docx / .pdf   Editable thesis template with guide notes
  User-Manual.docx / .pdf               Step-by-step user manual
  diagrams/                             ERD, Context Diagram, DFD Level 1, System Flowchart
screenshots/             Screens of every main part
tests/                   Automated tests
```

## 📝 About the documentation template

The template already contains the system-specific parts (objectives, scope, ERD, DFD, flowchart, data dictionary, tools, test cases). Parts that **must be your own** are marked with yellow **GUIDE** boxes:

- Background of the study → interview **your** target water refilling station
- Chapter 2 (Related Literature and Studies) → write from **real sources you actually read**
- Evaluation results → use **your own** survey data

## ⚠️ Please use this responsibly

This project is meant to help you **learn and build faster**, not to be submitted as-is. Your panel will ask you to explain the code, so study how it works:

- Understand every module before your defense (start with the `F` form handlers in `index.html`, where every record is checked and saved)
- Customize it for your target water refilling station and add your own features (SMS for deliveries, a map of delivery addresses, a rider app, online ordering…)
- Follow your school's rules on using reference code

## 🧰 Built with

HTML5 · CSS3 · Vanilla JavaScript · Android WebView (Java) · localStorage · GitHub Actions

## 📜 License

MIT, free for personal and educational use. See [LICENSE](LICENSE).

---

⭐ If this helped you, give the repo a star and follow the channel for the next free thesis system!
