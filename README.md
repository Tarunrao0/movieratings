# 🎬 Movie Ratings Tracker (Python + SQLite)

A mini project demonstrating how to design, query, and operate a relational database using **SQLite** and **Python**.  
Built to showcase practical backend/database skills for interviews and portfolio use.

---

## 🚀 Features

- User registration with simple uniqueness constraints
- Movie catalog with conflict resolution on duplicates
- Users can rate movies (1–10)
- Automatic replacement on re-rating
- Foreign key relationships
- SQL constraints & checks
- Indexing for query performance
- Aggregation queries (Top-rated movies)
- JOIN queries (User rating history)
- Clean Python wrapper functions around SQL operations

## 🏗️ Schema Design Highlights

| Concept | Implementation |
|--------|----------------|
| Primary Keys | Autoincrement |
| Constraints | `UNIQUE`, `CHECK`, `ON CONFLICT REPLACE` |
| Foreign Keys | With `CASCADE` deletes |
| Aggregation | `AVG()` for ratings |
| Indexing | On `movie_id` and `user_id` |
| Conflict Handling | Duplicate movie entries replaced |
| Normalization | 3 tables: Users, Movies, Ratings |

---

## 📁 Project Structure

```
movie_ratings/
│
├── main.py
├── database.py
├── schema.sql
└── README.md
```

---

## ▶️ Running the Project

### **1. Clone the repository**

```bash
git clone https://github.com/<your-username>/movie-ratings
cd movie-ratings
```

### **2. Run the script**

```bash
python3 main.py
```

You will see output similar to:

```
Top Movies:
Inception (2010): 10.00
Interstellar (2014): 9.00
Dune (2021): 8.00

Rating history for tarun:
Inception (2010): 10 stars
Interstellar (2014): 9 stars
```

