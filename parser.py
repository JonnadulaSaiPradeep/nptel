import sys
import json
import re

out_data = {}
for w in range(7, 13):
    with open(f"Week {w} Assignment {w}.txt", "r", encoding="utf-8") as f:
        content = f.read()
    
    # Split by "1 point"
    blocks = content.split("1 point")[1:]
    questions = []
    for block in blocks:
        block = block.strip()
        # Find "Yes, the answer is correct."
        try:
            q_and_opts, rest = block.split("Yes, the answer is correct.")
        except ValueError:
            print(f"Error on block in Week {w}:\n{block}")
            continue
            
        # In rest, find "Accepted Answers:"
        accepted_ans_split = rest.split("Accepted Answers:")
        correct = accepted_ans_split[1].strip()
        
        # Now parse q_and_opts.
        lines = [l.strip() for l in q_and_opts.split('\n') if l.strip() != '']
        
        opts = lines[-4:]
        question_text = "<br>".join(lines[:-4])
        
        questions.append({
            "question": question_text,
            "options": opts,
            "correct": correct
        })
    out_data[w] = {
        "title": f"Week {w} Assignment",
        "questions": questions
    }
    
with open("dump.json", "w", encoding="utf-8") as f:
    json.dump(out_data, f, indent=4)
print("Done")
