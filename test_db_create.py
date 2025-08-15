from database import init_db, save_interaction

init_db()
save_interaction("test question", "test answer", 0.5, 0.2)
print("Test interaction saved!")