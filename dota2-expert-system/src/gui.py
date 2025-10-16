import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText

from knowledge_base.heroes import ALL_HEROES
from engine import Dota2ExpertSystem
from experta import Fact

PLAYSTYLES = ['defensive', 'aggressive', 'vision', 'push', 'roam']

def start_gui():
    root = tk.Tk()
    root.title("Dota2 Hard Support Expert System")
    root.geometry("1100x700")

    # Top frame for lists
    top_frame = ttk.Frame(root, padding=8)
    top_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=False)

    # Master heroes list (left) with scrollbar
    master_frame = ttk.Frame(top_frame)
    master_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0,8))

    ttk.Label(master_frame, text="Все герои (правый клик — контекстное меню):").pack(anchor=tk.W)
    master_sb = ttk.Scrollbar(master_frame, orient='vertical')
    master_lb = tk.Listbox(master_frame, selectmode=tk.BROWSE, height=28, width=40, exportselection=False, yscrollcommand=master_sb.set)
    master_sb.config(command=master_lb.yview)
    master_lb.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    master_sb.pack(side=tk.RIGHT, fill=tk.Y)
    for h in ALL_HEROES:
        master_lb.insert(tk.END, h)

    # Selected enemies (middle) with label
    sel_frame = ttk.Frame(top_frame)
    sel_frame.pack(side=tk.LEFT, fill=tk.Y, expand=False, padx=(0,8))

    ttk.Label(sel_frame, text="Противники:").pack(anchor=tk.W)
    enemies_sb = ttk.Scrollbar(sel_frame, orient='vertical')
    enemies_selected_lb = tk.Listbox(sel_frame, selectmode=tk.EXTENDED, height=12, width=30, exportselection=False, yscrollcommand=enemies_sb.set)
    enemies_sb.config(command=enemies_selected_lb.yview)
    enemies_selected_lb.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    enemies_sb.pack(side=tk.RIGHT, fill=tk.Y)

    # Selected allies (right) with label
    allies_frame = ttk.Frame(top_frame)
    allies_frame.pack(side=tk.LEFT, fill=tk.Y, expand=False)

    ttk.Label(allies_frame, text="Союзники:").pack(anchor=tk.W)
    allies_sb = ttk.Scrollbar(allies_frame, orient='vertical')
    allies_selected_lb = tk.Listbox(allies_frame, selectmode=tk.EXTENDED, height=12, width=30, exportselection=False, yscrollcommand=allies_sb.set)
    allies_sb.config(command=allies_selected_lb.yview)
    allies_selected_lb.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    allies_sb.pack(side=tk.RIGHT, fill=tk.Y)

    # Context menu for master list
    context_menu = tk.Menu(root, tearoff=0)

    def add_enemy(hero):
        # avoid duplicates
        current = enemies_selected_lb.get(0, tk.END)
        if hero not in current:
            enemies_selected_lb.insert(tk.END, hero)

    def add_ally(hero):
        current = allies_selected_lb.get(0, tk.END)
        if hero not in current:
            allies_selected_lb.insert(tk.END, hero)

    def remove_enemy(hero):
        items = list(enemies_selected_lb.get(0, tk.END))
        if hero in items:
            idx = items.index(hero)
            enemies_selected_lb.delete(idx)

    def remove_ally(hero):
        items = list(allies_selected_lb.get(0, tk.END))
        if hero in items:
            idx = items.index(hero)
            allies_selected_lb.delete(idx)

    def on_master_right_click(event):
        # get item under cursor
        try:
            idx = master_lb.nearest(event.y)
            hero = master_lb.get(idx)
        except Exception:
            return
        # build menu depending on current membership
        context_menu.delete(0, tk.END)
        if hero in enemies_selected_lb.get(0, tk.END):
            context_menu.add_command(label="Удалить из противников", command=lambda h=hero: remove_enemy(h))
        else:
            context_menu.add_command(label="Добавить в противники", command=lambda h=hero: add_enemy(h))
        if hero in allies_selected_lb.get(0, tk.END):
            context_menu.add_command(label="Удалить из союзников", command=lambda h=hero: remove_ally(h))
        else:
            context_menu.add_command(label="Добавить в союзники", command=lambda h=hero: add_ally(h))
        context_menu.add_separator()
        context_menu.add_command(label="Показать теги", command=lambda h=hero: show_tags(h))
        # popup menu
        context_menu.tk_popup(event.x_root, event.y_root)

    def show_tags(hero):
        from knowledge_base.heroes import HERO_TAGS
        tags = HERO_TAGS.get(hero, [])
        messagebox.showinfo("Теги героя", f"{hero}: {', '.join(tags) if tags else 'нет тегов'}")

    # Bind right click to master list
    master_lb.bind("<Button-3>", on_master_right_click)  # Windows/Linux
    # Also support Mac (Control-Button-1)
    master_lb.bind("<Control-Button-1>", on_master_right_click)

    # Allow double-click on selected lists to remove
    def on_enemy_double_click(event):
        sel = enemies_selected_lb.curselection()
        if sel:
            enemies_selected_lb.delete(sel[0])

    def on_ally_double_click(event):
        sel = allies_selected_lb.curselection()
        if sel:
            allies_selected_lb.delete(sel[0])

    enemies_selected_lb.bind("<Double-Button-1>", on_enemy_double_click)
    allies_selected_lb.bind("<Double-Button-1>", on_ally_double_click)

    # Options and controls below
    opt_frame = ttk.LabelFrame(root, text="Параметры матча", padding=8)
    opt_frame.pack(side=tk.TOP, fill=tk.X, padx=8, pady=(8,0))

    ttk.Label(opt_frame, text="Стиль поддержки:").grid(row=0, column=0, sticky=tk.W, pady=2)
    playstyle_var = tk.StringVar(value='defensive')
    playstyle_menu = ttk.Combobox(opt_frame, textvariable=playstyle_var, values=PLAYSTYLES, state='readonly')
    playstyle_menu.grid(row=0, column=1, sticky=tk.W, pady=2)

    need_roam_var = tk.BooleanVar(value=False)
    ttk.Checkbutton(opt_frame, text="Нужен роум", variable=need_roam_var).grid(row=1, column=0, sticky=tk.W, pady=2)
    need_push_var = tk.BooleanVar(value=False)
    ttk.Checkbutton(opt_frame, text="Нужен пуш/сейв башен", variable=need_push_var).grid(row=1, column=1, sticky=tk.W, pady=2)
    need_save_var = tk.BooleanVar(value=False)
    ttk.Checkbutton(opt_frame, text="Нужен сильный сейв", variable=need_save_var).grid(row=2, column=0, sticky=tk.W, pady=2)

    # Buttons
    btn_frame = ttk.Frame(root, padding=8)
    btn_frame.pack(side=tk.TOP, fill=tk.X, padx=8, pady=(4,8))
    def on_recommend():
        enemies = list(enemies_selected_lb.get(0, tk.END))
        allies = list(allies_selected_lb.get(0, tk.END))
        playstyle = playstyle_var.get()
        need_roam = need_roam_var.get()
        need_push = need_push_var.get()
        need_save = need_save_var.get()

        engine = Dota2ExpertSystem()
        engine.reset()
        if enemies:
            engine.declare(Fact(enemy_heroes=enemies))
        if allies:
            engine.declare(Fact(allied_cores=allies))
        engine.declare(Fact(playstyle=playstyle))
        if need_roam:
            engine.declare(Fact(need_roam=True))
        if need_push:
            engine.declare(Fact(need_push=True))
        if need_save:
            engine.declare(Fact(need_save=True))

        try:
            engine.run()
            output = engine.recommend_heroes(top_n=12)
            result_text.configure(state='normal')
            result_text.delete('1.0', tk.END)
            result_text.insert(tk.END, output)
            result_text.configure(state='disabled')
        except Exception as e:
            messagebox.showerror("Ошибка", f"Во время запуска экспертной системы произошла ошибка:\n{e}")

    ttk.Button(btn_frame, text="Рекомендовать", command=on_recommend).pack(side=tk.LEFT, padx=4)
    ttk.Button(btn_frame, text="Очистить выбранных", command=lambda: (enemies_selected_lb.delete(0, tk.END), allies_selected_lb.delete(0, tk.END))).pack(side=tk.LEFT, padx=4)
    def on_quit():
        root.destroy()
    ttk.Button(btn_frame, text="Выход", command=on_quit).pack(side=tk.LEFT, padx=4)

    # Result area
    result_frame = ttk.LabelFrame(root, text="Результаты", padding=8)
    result_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=8, pady=(0,8))
    result_text = ScrolledText(result_frame, state='disabled', wrap=tk.WORD)
    result_text.pack(fill=tk.BOTH, expand=True)

    root.mainloop()

if __name__ == "__main__":
    start_gui()