import os
import random

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
except ImportError:
    print("\n[!] Error: missing libraries. Run: pip install arabic-reshaper python-bidi\n")
    exit()

# --- Helpers ---
def fix(text):
    return get_display(arabic_reshaper.reshape(text))

def p_ar(text):
    print(fix(text))

def i_ar(prompt):
    p_ar(prompt)
    return input().strip()

# --- File Management ---
def init_files():
    if not os.path.exists("questions.txt"):
        with open("questions.txt", "w", encoding="utf-8") as f:
            f.write("ما هي عاصمة مصر؟,القاهرة\nكم عدد قارات العالم؟,7\nما هو أكبر محيط؟,الهادي\nمن هو مكتشف الجاذبية؟,نيوتن\n")
    
    if not os.path.exists("answers.txt"):
        with open("answers.txt", "w", encoding="utf-8") as f:
            f.write("القاهرة\n7\nالهادي\nنيوتن\n")

def load_qs(path):
    qs = []
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                if ',' in line:
                    qs.append(line.strip().split(','))
    return qs

def load_ans(path):
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f]
    return []

# --- Logic ---
def get_grade(score, total):
    perc = (score / total * 100) if total > 0 else 0
    if perc >= 90: return "ممتاز"
    if perc >= 75: return "جيد جداً"
    if perc >= 50: return "مقبول"
    return "راسب"

def save_res(name, score, total):
    grade = get_grade(score, total)
    with open('final_report.txt', 'a', encoding='utf-8') as f:
        f.write(f"الطالب: {name} | الدرجة: {score}/{total} | التقدير: {grade}\n")

def run_quiz(qs, name):
    score = 0
    roasts = [
        "إيه يا نجم؟ ركز شوية الله يكرمك!",
        "غلط يا باشا.. شكلك كنت نايم!",
        "يا خسارة تعليم زويل فيك!",
        "الذكاء العام ليك فين يا معلم؟"
    ]
    
    for i, (q, a) in enumerate(qs):
        p_ar(f"\n--- سؤال {i+1}/{len(qs)} ---")
        p_ar(q)
        
        while True:
            u = i_ar("إجابتك (أو ؟ للتلميح): ")
            if u in ['؟', '?']:
                p_ar(f" أول حرف: {a[0]}")
                continue
            if u: break
            
        if u.lower() == a.lower():
            score += 1
            p_ar(" عاش يا وحش , إجابة صحيحة!")
        else:
            p_ar(f" {random.choice(roasts)}")
            p_ar(f"الصح: {a}")
            
    return score

# --- Screens ---
def show_leaderboard():
    p_ar("\n--- لوحة الشرف ---")
    if not os.path.exists('final_report.txt'):
        p_ar("لا يوجد سجلات.")
        return
    
    with open('final_report.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        for line in lines[-10:]:
            p_ar(line.strip())

def main():
    init_files()
    while True:
        p_ar("\n" + "="*30)
        p_ar("مسابقة زويل - الفريق 5")
        p_ar("="*30)
        p_ar("1. ابدأ المسابقة")
        p_ar("2. تصحيح آلي من ملف")
        p_ar("3. لوحة الشرف")
        p_ar("4. مسح السجل")
        p_ar("5. خروج")
        
        c = i_ar("الاختيار: ")
        
        if c == '1':
            name = i_ar("الاسم: ")
            if not name: continue
            qs = load_qs("questions.txt")
            if not qs: continue
            random.shuffle(qs)
            s = run_quiz(qs, name)
            save_res(name, s, len(qs))
            p_ar(f"\nانتهيت يا {name}. الدرجة: {s}/{len(qs)}")
            
        elif c == '2':
            qs = load_qs("questions.txt")
            ans = load_ans("answers.txt")
            if not qs or not ans: continue
            limit = min(len(qs), len(ans))
            s = sum(1 for i in range(limit) if qs[i][1].lower() == ans[i].lower())
            save_res("طالب آلي", s, limit)
            p_ar(f"تم التصحيح. النتيجة: {s}/{limit}")
            
        elif c == '3':
            show_leaderboard()
            
        elif c == '4':
            open('final_report.txt', 'w').close()
            p_ar("تم المسح.")
            
        elif c == '5':
            break

if __name__ == "__main__":
    main()