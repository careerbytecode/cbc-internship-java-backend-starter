# Day 9: Your first web server

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day9.png)

> How: open Day 9 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day9.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- HttpServer comes inside the JDK
- A handler answers one path
- GET reads, other verbs get 405

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-java-backend` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-java-backend.git` (first time only), then `%cd cbc-internship-java-backend` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-09` (it is fine if it is already there).
3. Make the file `day-09/Server.java`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-09/Server.java =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-09/Server.java`. Colab: start a new cell with the line `%%writefile day-09/Server.java`, paste the script under it and run the cell.
4. Make the file `day-09/run.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-09/run.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-09/run.py`. Colab: start a new cell with the line `%%writefile day-09/run.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-09/run.py`. Colab: `!python day-09/run.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day9.png`.
7. Open your repo in GitHub Codespaces or VS Code and pull the latest starter files (`git pull`).
8. Make day-09/Server.java and day-09/run.py, then run: `python day-09/run.py`
9. Run java -cp build Server serve and open http://localhost:8080/orders (Codespaces opens the port for you).
10. Finish `day-09/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day9.png` and add the line `![output](output_day9.png)`.
11. Save it on GitHub: `git add .` then `git commit -m "Day 9: Your first web server"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
12. Open https://github.com/<your-username>/cbc-internship-java-backend/tree/main/day-09 and check your files are there. Copy that address, paste it in the Day 9 box below and press Send. Day 10 opens at once.
13. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-java-backend` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Answer /health and /orders for your practice shop.

## Run
```
python day-09/run.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
