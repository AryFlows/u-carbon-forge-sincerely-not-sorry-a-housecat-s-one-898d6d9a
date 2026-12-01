import os

line = "Sorry about the coffee on your keyboard \u2014 it sat there for three hours, so I knocked it over before you drank something even I wouldn't touch."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
