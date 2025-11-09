import tkinter as tk
from tkinter import messagebox
import time
import difflib
import random


paragraphs = [
    "Artificial intelligence is transforming the world by enabling machines to learn from experience and perform human-like tasks.",
    "Python is a powerful programming language that is easy to learn and widely used in data science and AI research.",
    "Typing practice helps improve speed, accuracy, and confidence while using computers for daily tasks.",
    "Face recognition and speech processing are two fascinating applications of artificial intelligence in modern technology."
]


test_text = random.choice(paragraphs)

class TypingTest:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Typing Speed & Accuracy Analyzer")
        self.root.geometry("900x600")
        self.root.configure(bg="#1e1e2f")

        self.start_time = None
        self.end_time = None

        
        tk.Label(root, text="AI Typing Speed & Accuracy Analyzer", font=("Arial", 20, "bold"),
                 bg="#1e1e2f", fg="#00ff99").pack(pady=20)

        
        self.text_display = tk.Text(root, height=7, width=90, wrap='word', font=("Consolas", 14), bg="#2e2e3f", fg="white")
        self.text_display.insert(tk.END, test_text)
        self.text_display.config(state='disabled')
        self.text_display.pack(pady=10)

        
        self.entry = tk.Text(root, height=7, width=90, wrap='word', font=("Consolas", 14), bg="#2e2e3f", fg="#00ffcc")
        self.entry.pack(pady=10)
        self.entry.bind("<KeyPress>", self.start_timer)

        
        self.result_label = tk.Label(root, text="", font=("Arial", 14), bg="#1e1e2f", fg="#ffcc00")
        self.result_label.pack(pady=20)

        
        tk.Button(root, text="Check Result", command=self.calculate_result, bg="#00cc99", fg="white",
                  font=("Arial", 12, "bold"), width=20).pack(pady=5)
        tk.Button(root, text="Reset Test", command=self.reset_test, bg="#cc3366", fg="white",
                  font=("Arial", 12, "bold"), width=20).pack(pady=5)

    def start_timer(self, event):
        if not self.start_time:
            self.start_time = time.time()

    def calculate_result(self):
        if not self.start_time:
            messagebox.showinfo("Info", "Start typing first!")
            return

        self.end_time = time.time()
        total_time = self.end_time - self.start_time
        typed_text = self.entry.get("1.0", tk.END).strip()

        
        word_count = len(typed_text.split())
        wpm = (word_count / total_time) * 60

        
        similarity = difflib.SequenceMatcher(None, typed_text, test_text).ratio()
        accuracy = similarity * 100

        
        typed_words = typed_text.split()
        actual_words = test_text.split()
        mistakes = [aw for tw, aw in zip(typed_words, actual_words) if tw != aw]

         
        result_text = (
            f"Time Taken: {total_time:.2f} sec\n"
            f"Words Typed: {word_count}\n"
            f"Typing Speed: {wpm:.2f} WPM\n"
            f"Accuracy: {accuracy:.2f}%\n"
            f"Mistakes: {len(mistakes)} words"
        )

        self.result_label.config(text=result_text)
        if accuracy > 90:
            feedback = "Excellent typing! 🎉 Keep it up!"
        elif accuracy > 75:
            feedback = "Good job! Just a little more practice."
        else:
            feedback = "Needs improvement — focus on accuracy first."

        messagebox.showinfo("Performance Feedback", feedback)

    def reset_test(self):
        global test_text
        self.start_time = None
        self.end_time = None
        test_text = random.choice(paragraphs)
        self.text_display.config(state='normal')
        self.text_display.delete("1.0", tk.END)
        self.text_display.insert(tk.END, test_text)
        self.text_display.config(state='disabled')
        self.entry.delete("1.0", tk.END)
        self.result_label.config(text="")

root = tk.Tk()
TypingTest(root)
root.mainloop()

