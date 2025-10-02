import ttkbootstrap as ttk
from tkinter import messagebox
import tkinter as tk
import webbrowser
import os


HISTORY_FILE = "search_history.txt"

if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        search_history = f.read().splitlines()
else:
    search_history = []



def perform_search(event=None):
    query = search_entry.get().strip()
    engine = search_engine.get()
    if query:
        if engine == "Google":
            url = f"https://www.google.com/search?q={query}"
        elif engine == "Bing":
            url = f"https://www.bing.com/search?q={query}"
        elif engine == "YouTube":
            url = f"https://www.youtube.com/results?search_query={query}"
        elif engine == "Wikipedia":
            url = f"https://en.wikipedia.org/wiki/{query.replace(' ', '_')}"
        elif engine == "Aparat":
            url = f"https://www.aparat.com/result/{query}"
        elif engine == "DuckDuckGo":
            url = f"https://duckduckgo.com/?q={query}"
        else:
            url = f"https://www.google.com/search?q={query}"

        webbrowser.open(url)

        item = f"{engine}: {query}"
        search_history.append(item)
        save_history()
        update_history()
        search_entry.delete(0, "end")
    else:
        messagebox.showwarning("Warning", "Please enter a search query.")


def update_history():
    history_list.delete(0, "end")
    for item in reversed(search_history[-15:]):
        history_list.insert("end", item)


def save_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(search_history))


def clear_history():
    global search_history
    search_history = []
    save_history()
    update_history()


def search_from_history(event):
    selection = history_list.curselection()
    if selection:
        item = history_list.get(selection[0])
        query = item.split(": ", 1)[1]
        search_entry.delete(0, "end")
        search_entry.insert(0, query)
        perform_search()


def delete_selected_history(event=None):
    selection = history_list.curselection()
    if selection:
        idx = selection[0]
        item = history_list.get(idx)
        search_history.remove(item)
        save_history()
        update_history()



def toggle_theme():
    current = app.style.theme.name
    if "dark" in current:
        app.style.theme_use("cosmo")
        history_list.config(bg="#f8f9fa", fg="black", selectbackground="#0078D7")
    else:
        app.style.theme_use("darkly")
        history_list.config(bg="#1e1e1e", fg="white", selectbackground="#0078D7")



app = ttk.Window(themename="darkly")
app.title("Seekr")
app.geometry("600x500")


app.option_add("*Font", ("Segoe UI", 11))


frame_top = ttk.Frame(app, padding=10)
frame_top.pack(fill="x")

search_entry = ttk.Entry(frame_top, width=40, bootstyle="info")
search_entry.pack(side="left", padx=5)
search_entry.bind("<Return>", perform_search)

search_engine = ttk.Combobox(
    frame_top,
    values=["Google", "Bing", "YouTube", "Wikipedia", "Aparat", "DuckDuckGo"],
    state="readonly",
    width=12,
)
search_engine.set("Google")
search_engine.pack(side="left", padx=5)

search_btn = ttk.Button(frame_top, text="🔍 Search", bootstyle="primary", command=perform_search)
search_btn.pack(side="left", padx=5)


frame_buttons = ttk.Frame(app, padding=10)
frame_buttons.pack(fill="x")

clear_btn = ttk.Button(frame_buttons, text="🗑️ Clear History", bootstyle="danger", command=clear_history)
clear_btn.pack(side="left", padx=5)

theme_btn = ttk.Button(frame_buttons, text="🌓 Toggle Theme", bootstyle="secondary", command=toggle_theme)
theme_btn.pack(side="left", padx=5)


ttk.Label(app, text="Search History:", bootstyle="secondary").pack(anchor="w", padx=10)


history_list = tk.Listbox(
    app,
    height=12,
    bg="#1e1e1e",
    fg="white",
    selectbackground="#0078D7",
    relief="flat",
    font=("Segoe UI", 10),
)
history_list.pack(fill="both", expand=True, padx=10, pady=5)


history_list.bind("<Double-1>", search_from_history)
app.bind("<Delete>", delete_selected_history)


update_history()


app.mainloop()