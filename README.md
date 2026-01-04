# E-Commerce Product Catalog

A full-stack product catalog application built with **Python Flask**, **SQLAlchemy**, and **PostgreSQL**. This project demonstrates Object-Relational Mapping (ORM) concepts, database containerization, and dynamic web reporting.

## 🚀 Features

*   **Product Management**: Full CRUD (Create, Read, Update, Delete) for products, categories, and reviews.
*   **Advanced ORM**: Handles One-to-Many and Many-to-Many relationships with cascading deletes.
*   **SQL Runner**: Built-in tool to execute raw SQL queries and **download results as CSV** [web:159][web:173].
*   **Dockerized**: Zero-config setup using Docker Compose for the PostgreSQL database.
*   **Data Seeding**: Automated script to populate the database with realistic dummy data.

## 🛠️ Tech Stack

*   **Language**: Python 3.14
*   **Web Framework**: Flask
*   **Database**: PostgreSQL (via Docker)
*   **ORM**: SQLAlchemy
*   **Tools**: Docker Desktop, DBeaver

## 📦 How to Run

1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/flask-ecommerce-catalog.git
    cd flask-ecommerce-catalog
    ```

2.  **Start the Database**
    Make sure Docker Desktop is running, then spin up the container:
    ```bash
    docker-compose up -d
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Seed Data (Optional)**
    Populate the database with sample products and reviews:
    ```bash
    python add_data.py
    ```

5.  **Run the App**
    ```bash
    python app.py
    ```
    Visit `http://localhost:5000` in your browser.

## 🗃️ Database Schema

The project models a real-world e-commerce inventory:
*   **Category** 1 ↔ N **Products**
*   **Product** 1 ↔ N **Reviews**
*   **Product** N ↔ N **Tags** (via Association Table)

## 📝 License

This project is for educational purposes.
