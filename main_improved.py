import tkinter as tk
from tkinter import messagebox
import os
import random

# قائمة الردود عند الخطأ
قائمة_الردود = [
    "إيه يا نجم؟ ركز شوية الله يكرمك!",
    "الإجابة دي انت مخترعها يعني؟",
    "غلط يا باشا.. شكلك كنت نايم في المحاضرة!",
    "يا خسارة تعليم زويل فيك يا شيخ!",
    "يا نهار اسوووود! مين قال لك الإجابة دي؟",
    "استحالة حاسبات زويل تخرج طالب يجاوب زي كده!",
    "الذكاء العام ليك فين يا معلم؟"
]

def load_data(filename):
    questions = []
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                if ',' in line:
                    questions.append(line.strip().split(','))
    return questions

def save_to_file(name, score, total):
    grade = get_grade_status(score, total)
    line = f"الطالب: {name} | الدرجة: {score}/{total} | التقدير: {grade}"
    with open('final_report.txt', 'a', encoding='utf-8') as f:
        f.write(line + "\n")

def read_leaderboard():
    results = []
    if os.path.exists('final_report.txt'):
        with open('final_report.txt', 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if "الدرجة:" in line and "|" in line:
                    try:
                        parts = line.split("|")
                        name_part = parts[0].replace("الطالب:", "").strip()
                        score_part = parts[1].replace("الدرجة:", "").strip()
                        s_val = int(score_part.split("/")[0])
                        t_val = int(score_part.split("/")[1])
                        results.append((name_part, s_val, t_val))
                    except (ValueError, IndexError):
                        continue
    return results

def clear_report_file():
    if os.path.exists('final_report.txt'):
        with open('final_report.txt', 'w', encoding='utf-8') as f:
            f.write("")
        return True
    return False

def check_name(name):
    return bool(name.strip())

def clean_text(text):
    return text.strip().lower()

def validate_answer_input(user_input):
    return bool(user_input.strip())

def get_first_hint(correct_answer):
    return correct_answer[0] if correct_answer else ""

def calculate_percentage(score, total):
    return (score / total * 100) if total > 0 else 0

def get_grade_status(score, total):
    perc = calculate_percentage(score, total)
    if perc >= 90: return "ممتاز"
    if perc >= 75: return "جيد جداً"
    if perc >= 50: return "مقبول"
    return "راسب"

def compare_ans(u_ans, c_ans):
    return clean_text(u_ans) == clean_text(c_ans)

def get_performance_message(score, total):
    perc = calculate_percentage(score, total)
    if perc >= 90: return "أداء رائع! انت نجم زويل الحقيقي!"
    if perc >= 75: return "كويس جداً! كمل على كده!"
    if perc >= 50: return "مقبول.. بس ممكن تبقى أحسن!"
    return "يا خسارة.. راجع نفسك شوية!"

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("مسابقة زويل - الفريق 5")
        self.root.geometry("600x650")
        self.root.configure(bg="#f8f9fa")
        
        self.score = 0
        self.current_q = 0
        self.user_name = ""
        self.qs = []
        self.hints_used = 0
        
        self.setup_ui()

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def setup_ui(self):
        self.clear()
        tk.Label(self.root, text="أهلاً بك في مسابقة زويل", 
                 font=("Tajawal", 22, "bold"), bg="#f8f9fa", fg="#2c3e50").pack(pady=40)
        
        tk.Label(self.root, text="اكتب اسمك هنا:", font=("Tajawal", 12), bg="#f8f9fa").pack()
        self.name_ent = tk.Entry(self.root, font=("Arial", 14), width=25, justify="center", bd=2, relief="groove")
        self.name_ent.pack(pady=10)
        
        tk.Label(self.root, text="اختار مستوى الصعوبة:", 
                 font=("Tajawal", 13, "bold"), bg="#f8f9fa").pack(pady=20)
        
        levels = [
            ("سهل (Easy)", "easy.txt", "#2ecc71"),
            ("متوسط (Medium)", "medium.txt", "#f39c12"),
            ("صعب (Hard)", "hard.txt", "#e74c3c")
        ]
        
        for text, file, color in levels:
            tk.Button(self.root, text=text, command=lambda f=file: self.start(f),
                      bg=color, fg="white", width=20, font=("Tajawal", 11, "bold"), 
                      cursor="hand2", bd=0, pady=8).pack(pady=5)
        
        tk.Button(self.root, text="عرض لوحة الشرف", command=self.show_leaderboard_screen,
                  bg="#9b59b6", fg="white", width=20, font=("Tajawal", 11, "bold"), 
                  cursor="hand2", bd=0, pady=8).pack(pady=20)

    def start(self, filename):
        self.user_name = self.name_ent.get()
        if not check_name(self.user_name):
            messagebox.showwarning("تنبيه", "اكتب اسمك الأول يا بطل!")
            return
        
        self.qs = load_data(filename)
        if not self.qs:
            messagebox.showerror("خطأ", "الملف غير موجود أو فارغ!")
            return
        
        random.shuffle(self.qs)
        self.current_q = 0
        self.score = 0
        self.hints_used = 0
        self.show_q()

    def show_q(self):
        self.clear()
        if self.current_q < len(self.qs):
            q_data = self.qs[self.current_q]
            
            tk.Label(self.root, text=f"سؤال {self.current_q + 1} من {len(self.qs)}", 
                     font=("Arial", 10), bg="#f8f9fa", fg="#7f8c8d").pack(pady=10)
            
            tk.Label(self.root, text=q_data[0], font=("Tajawal", 16, "bold"), 
                     wraplength=500, bg="#f8f9fa", fg="#2c3e50").pack(pady=30)
            
            self.ans_ent = tk.Entry(self.root, font=("Arial", 14), width=30, justify="center", bd=2, relief="solid")
            self.ans_ent.pack(pady=10)
            self.ans_ent.focus()
            
            btn_frame = tk.Frame(self.root, bg="#f8f9fa")
            btn_frame.pack(pady=30)
            
            tk.Button(btn_frame, text="تأكيد الإجابة", command=self.check, 
                      bg="#3498db", fg="white", font=("Tajawal", 11, "bold"), width=15).pack(side="left", padx=10)
            tk.Button(btn_frame, text="تلميح", command=self.show_hint, 
                      bg="#9b59b6", fg="white", font=("Tajawal", 11, "bold"), width=10).pack(side="left", padx=10)
            
            self.root.bind('<Return>', lambda e: self.check())
        else:
            self.finish()

    def show_hint(self):
        correct = self.qs[self.current_q][1]
        hint = get_first_hint(correct)
        self.hints_used += 1
        messagebox.showinfo("تلميح", f"أول حرف في الإجابة هو: {hint}")

    def check(self):
        u = self.ans_ent.get()
        if not validate_answer_input(u):
            messagebox.showwarning("تنبيه", "اكتب إجابة الأول يا معلم!")
            return
        
        c = self.qs[self.current_q][1]
        if compare_ans(u, c):
            self.score += 1
            messagebox.showinfo("صح", "إجابة صحيحة.. الله ينور!")
        else:
            roast = random.choice(قائمة_الردود)
            messagebox.showerror("خطأ", f"{roast}\n\nالإجابة الصح هي: {c}")
        
        self.current_q += 1
        self.show_q()

    def finish(self):
        self.clear()
        save_to_file(self.user_name, self.score, len(self.qs))
        
        perc = calculate_percentage(self.score, len(self.qs))
        grade = get_grade_status(self.score, len(self.qs))
        msg = get_performance_message(self.score, len(self.qs))
        
        result_text = (
            f"انتهت المسابقة يا {self.user_name}!\n\n"
            f"درجتك: {self.score} من {len(self.qs)}\n"
            f"النسبة: {round(perc, 1)}%\n"
            f"التقدير: {grade}\n"
            f"تلميحات: {self.hints_used}\n\n"
            f"{msg}"
        )
        
        tk.Label(self.root, text=result_text, font=("Tajawal", 14, "bold"), 
                 bg="#f8f9fa", fg="#2c3e50", justify="center").pack(pady=50)
        
        btn_frame = tk.Frame(self.root, bg="#f8f9fa")
        btn_frame.pack(pady=20)
        
        btns = [
            ("العب تاني", self.setup_ui, "#3498db"),
            ("لوحة الشرف", self.show_leaderboard_screen, "#9b59b6"),
            ("خروج", self.root.quit, "#e74c3c")
        ]
        
        for text, cmd, color in btns:
            tk.Button(btn_frame, text=text, command=cmd, bg=color, fg="white", 
                      font=("Tajawal", 10, "bold"), width=12).pack(side="left", padx=5)

    def show_leaderboard_screen(self):
        self.clear()
        results = read_leaderboard()
        
        tk.Label(self.root, text="لوحة الشرف", font=("Tajawal", 20, "bold"), 
                 bg="#f8f9fa", fg="#2c3e50").pack(pady=20)
        
        if not results:
            tk.Label(self.root, text="لا يوجد سجلات حالياً", font=("Arial", 12), bg="#f8f9fa").pack(pady=40)
        else:
            sorted_res = sorted(results, key=lambda x: (x[1]/x[2]) if x[2]>0 else 0, reverse=True)
            
            container = tk.Frame(self.root, bg="white", bd=1, relief="solid")
            container.pack(pady=10, padx=20, fill="both")
            
            for i, (name, score, total) in enumerate(sorted_res[:10]):
                p = round(calculate_percentage(score, total), 1)
                bg_color = "#f1f2f6" if i % 2 == 0 else "white"
                row = tk.Frame(container, bg=bg_color)
                row.pack(fill="x")
                tk.Label(row, text=f"{i+1}. {name}", font=("Arial", 11), bg=bg_color, width=20, anchor="w").pack(side="left", padx=10, pady=5)
                tk.Label(row, text=f"{score}/{total}", font=("Arial", 11), bg=bg_color, width=10).pack(side="left", pady=5)
                tk.Label(row, text=f"{p}%", font=("Arial", 11, "bold"), bg=bg_color, width=10).pack(side="right", padx=10, pady=5)
        
        tk.Button(self.root, text="امسح السجل", command=self.confirm_clear, 
                  bg="#e74c3c", fg="white", font=("Tajawal", 10)).pack(pady=10)
        tk.Button(self.root, text="رجوع للقائمة", command=self.setup_ui, 
                  bg="#34495e", fg="white", font=("Tajawal", 10)).pack()

    def confirm_clear(self):
        if messagebox.askyesno("تأكيد", "هل تريد مسح جميع البيانات؟"):
            clear_report_file()
            self.show_leaderboard_screen()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()