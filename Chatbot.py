import tkinter as tk
from tkinter import font
import webbrowser
import spacy

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# Intent classification using NLP
def handle_query(user_input):
    doc = nlp(user_input.lower())
    tokens = [token.text for token in doc]

    if any(word in tokens for word in ["admission", "apply", "entrance", "admit"]):
        return "📌 Admission Process:\n- Apply online through the college portal.\n- Or manually through the College office."
    elif any(word in tokens for word in ["courses", "programs", "degrees"]):
        return "📚 Courses Offered:\n- B.Tech in CS, Mechanical, Civil, ECE, AIML, DS, EEE, etc."
    elif any(word in tokens for word in ["facilities", "campus", "infrastructure"]):
        return "🏫 Campus Facilities:\n- Library, Wi-Fi, Cafeteria, Hostel, Sports Complex, Labs, Parking, Seminar Halls, Auditorium."
    elif any(word in tokens for word in ["contact", "address", "phone", "email"]):
        return "📞 Contact Info:\n- Email: info@bldeacet.edu\n- Phone: +91-9611871952\n- Address: Ashram Rd, Vijayapura, Karnataka 586103"
    elif any(word in tokens for word in ["events", "clubs", "fest", "activities"]):
        return "🎉 Events and Clubs:\n- Tech Fest, Cultural Fest, Hackathons, Debate Club, Music Club, Chess Club, Workshops."
    elif any(word in tokens for word in ["fee", "fees", "cost", "scholarship"]):
        return "💰 Fee Structure:\n- ₹75,000–₹3,50,000 per year.\n- Scholarships available for meritorious students."
    elif any(word in tokens for word in ["classroom", "classes", "labs"]):
        return "🏫 Classroom Info:\n- 1st Year: Block D\n- 2nd & 3rd Year: Course-specific floors\n- Labs: Adjacent to respective blocks."
    elif any(word in tokens for word in ["principal", "principal office"]):
        return "👨‍🏫 Principal's Office:\n- Located in the Administrative Block."
    elif any(word in tokens for word in ["hod", "chamber"]):
        return "📋 HOD Chambers:\n- Each department has its own HOD chamber.\n- ECE HOD: Block A."
    elif "library" in tokens:
        return "📚 Library:\n- Near D Block.\n- Open 9 AM to 6 PM on weekdays."
    elif "store" in tokens or "storeroom" in tokens:
        return "📦 Store Room:\n- Behind the Mechanical Department."
    elif "cultural" in tokens:
        return "🎭 Cultural Room:\n- Opposite to D Block."
    elif "seminar" in tokens or "hall" in tokens:
        return "📡 ECE Seminar Hall:\n- Ground floor, near admission cell."
    elif "auditorium" in tokens:
        return "🏟️ Auditorium:\n- Near Central Library, opposite Cafeteria. Capacity: 500+"
    elif "hostel" in tokens:
        return "🏨 Hostel Info:\n- Boys: Behind D Block\n- Girls: Near Ashram Road\n- Rooms: 2/3 sharing with attached bathrooms."
    elif "website" in tokens or "portal" in tokens:
        webbrowser.open("https://www.bldeacet.ac.in")
        return "🌐 Redirecting you to the college website..."
    else:
        webbrowser.open("https://www.bldeacet.ac.in")
        return "🤔 I'm not sure I understood your question.\n💡 You may visit our website for more information."

# GUI response handler
def respond():
    user_input = entry.get()
    if user_input.lower() == "exit":
        root.destroy()
    else:
        response = handle_query(user_input)
        output.config(state="normal")
        output.insert(tk.END, "👤 You: " + user_input + "\n", "user")
        output.insert(tk.END, "🤖 BLDEACET: " + response + "\n\n", "BLDEACET")
        output.config(state="disabled")
        entry.delete(0, tk.END)

# GUI setup
root = tk.Tk()
root.title("CollegeBot – BLDEACET Campus Assistant")
root.geometry("900x600")
root.configure(bg="#121212")

# Fonts
user_font = font.Font(family="Segoe UI", size=14, weight="bold")
bot_font = font.Font(family="Segoe UI", size=14, weight="bold")
header_font = font.Font(family="Segoe UI", size=20, weight="bold")

# Header
header = tk.Label(root, text="🎓 CollegeBot – BLDEACET Campus Assistant", font=header_font, bg="#121212", fg="#00bfff")
header.pack(pady=(15, 5))

# Chat Frame
frame = tk.Frame(root, bg="#121212")
frame.pack(padx=10, pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

output = tk.Text(frame, height=20, width=95, state="disabled", wrap="word", bg="#1e1e1e", fg="#ffffff", yscrollcommand=scrollbar.set)
output.pack()
scrollbar.config(command=output.yview)

output.tag_config("user", foreground="#00bfff", font=user_font)
output.tag_config("BLDEACET", foreground="#ffffff", font=bot_font)

# Initial Greeting
output.config(state="normal")
output.insert(tk.END, "🤖 BLDEACET: Hello! 👋 Welcome to CollegeBot.\nAsk me anything about admissions, courses, fees, campus, classrooms, hostel, or visit our website.\n\n", "BLDEACET")
output.config(state="disabled")

# Entry and Button
entry_frame = tk.Frame(root, bg="#121212")
entry_frame.pack(pady=10)

entry = tk.Entry(entry_frame, width=60, font=user_font, bg="#1e1e1e", fg="#00ffcc", insertbackground="#00ffcc")
entry.pack(side=tk.LEFT, padx=(0, 10))
entry.bind("<Return>", lambda event: respond())

send_button = tk.Button(entry_frame, text="Send", command=respond, font=user_font, bg="#00bfff", fg="black", activebackground="#0099cc", activeforeground="white")
send_button.pack(side=tk.LEFT)

root.mainloop()
