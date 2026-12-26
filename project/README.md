# Inventory Control System
#### Video Demo: <https://youtu.be/uibGWZkZx9k>
#### Description:

## Overview
The **Inventory Control System** is a full-stack web application developed as my final project for Harvard's CS50x. The primary goal of this application is to provide small businesses, workshops, or individual users with a clean, intuitive, and reliable platform to manage their product stock in real time. Users can create a personal account, securely log in, add new inventory items with specific quantities and unit prices, filter products dynamically by description, and track the total monetary value of their entire stock automatically.

Originally, I prototyped this project using purely client-side technologies (HTML, CSS, and JavaScript with `localStorage`). However, to ensure data persistence across different devices, improve security, and apply the full-stack concepts taught in the second half of CS50x, I refactored the application to include a Python backend powered by Flask and a relational SQLite database.

## Features
* **User Authentication:** Secure registration and login system using password hashing and server-side sessions so each user has access only to their own private inventory.
* **Add Products:** An interactive form allowing users to input a product name, description, quantity (amount), and unit price (value), with automatic validation to prevent empty or invalid entries.
* **Real-Time Filtering:** A live search bar that filters the inventory table instantly by product description without requiring a page reload.
* **Automatic Valuation:** Dynamic calculation of each item's subtotal (`amount × value`) and the overall total value of all listed products.
* **Delete Functionality:** One-click removal of items from both the user interface and the SQLite database.

## File Structure and Architecture
The project follows the standard Flask directory structure to keep backend logic, database storage, HTML templates, and static assets clearly separated:

* **`app.py`:** This is the core backend file built with the Flask framework. It manages application configuration, session handling, user authentication (`/login`, `/register`, `/logout`), and the RESTful API endpoints (`/api/products`) that handle creating, reading, and deleting records in the database. It uses `werkzeug.security` to hash passwords before storing them and enforces login protection on inventory routes.
* **`estoque.db`:** The SQLite3 relational database file. It contains two main tables: `users` (storing `id`, `username`, and `hash`) and `products` (storing `id`, `user_id` as a foreign key, `product`, `description`, `amount`, and `value`).
* **`templates/login.html`:** The authentication interface. It features a clean, responsive card layout that allows users to toggle between logging into an existing account and registering a new one, displaying clear feedback messages when credentials are invalid or a username is already taken.
* **`templates/index.html`:** The main dashboard of the application. It displays the navigation bar with the logged-in user's status, the input form for adding new products, the search filter input, the responsive inventory table, and the summary footer displaying the total stock value.
* **`static/styles.css`:** Custom stylesheet responsible for the visual design, layout alignment, color palette, button hover states, and responsive table formatting across desktop and mobile screens.
* **`static/script.js`:** Handles all client-side interactivity. Instead of reloading the page on every action, `script.js` uses the JavaScript `fetch()` API to communicate asynchronously with `app.py`, dynamically rendering table rows, updating the total currency calculation in real time, and filtering displayed rows as the user types in the search bar.

## Design Choices and Challenges
One of the main design decisions I faced was choosing between traditional server-side rendering with Jinja2 templates versus a single-page-style interaction using JavaScript `fetch()` calls to a Flask JSON API. I chose the `fetch()` approach because inventory management involves frequent, small actions—such as adding multiple items in a row, filtering, and deleting—where full page reloads feel slow and disruptive. Combining Flask's security and SQLite persistence with JavaScript's DOM manipulation provided the best user experience.

Another important consideration was data isolation and security. Early in development, storing data in the browser's `localStorage` meant anyone using the same computer could view or alter the inventory, and passwords were not properly protected. Migrating to SQLite with a `user_id` foreign key constraint ensured that every database query strictly scopes data to the currently authenticated session.

## How to Run Locally
1. Clone or download the `project` directory.
2. Ensure Python 3 and Flask are installed (`pip install flask`).
3. Navigate to the `project` folder in your terminal and run `python app.py`.
4. Open the local URL provided in the terminal (usually `http://127.0.0.1:5000`), register a new account, and start managing your inventory.
