
import tkinter as tk
from tkinter import messagebox
import json, os

FILE = "books.json"
books = []

def load():
    global books
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            books = json.load(f)

def save():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=4, ensure_ascii=False)

def update_list(data=None):
    listbox.delete(0, tk.END)
    for b in (data if data else books):
        listbox.insert(tk.END, f"{b['title']} | {b['author']} | {b['genre']} | {b['pages']} стр.")

def add_book():
    title = title_entry.get().strip()
    author = author_entry.get().strip()
    genre = genre_entry.get().strip()
    pages = pages_entry.get().strip()

    if not title or not author or not genre or not pages:
        messagebox.showerror("Ошибка", "Все поля должны быть заполнены")
        return

    try:
        pages = int(pages)
    except:
        messagebox.showerror("Ошибка", "Страницы должны быть числом")
        return

    book = {"title": title, "author": author, "genre": genre, "pages": pages}
    books.append(book)
    update_list()
    save()

def filter_books():
    genre = genre_filter.get().strip()
    min_pages = pages_filter.get().strip()

    filtered = books

    if genre:
        filtered = [b for b in filtered if b["genre"].lower() == genre.lower()]
    if min_pages:
        try:
            min_pages = int(min_pages)
            filtered = [b for b in filtered if b["pages"] > min_pages]
        except:
            messagebox.showerror("Ошибка", "Страницы должны быть числом")
            return

    update_list(filtered)

root = tk.Tk()
root.title("Book Tracker")

# Fields
tk.Label(root, text="Название").pack()
title_entry = tk.Entry(root)
title_entry.pack()

tk.Label(root, text="Автор").pack()
author_entry = tk.Entry(root)
author_entry.pack()

tk.Label(root, text="Жанр").pack()
genre_entry = tk.Entry(root)
genre_entry.pack()

tk.Label(root, text="Страницы").pack()
pages_entry = tk.Entry(root)
pages_entry.pack()

tk.Button(root, text="Добавить книгу", command=add_book).pack(pady=5)

# List
listbox = tk.Listbox(root, width=60)
listbox.pack(pady=10)

# Filters
tk.Label(root, text="Фильтр по жанру").pack()
genre_filter = tk.Entry(root)
genre_filter.pack()

tk.Label(root, text="Страницы больше чем").pack()
pages_filter = tk.Entry(root)
pages_filter.pack()

tk.Button(root, text="Применить фильтр", command=filter_books).pack(pady=5)

load()
update_list()

root.mainloop()
