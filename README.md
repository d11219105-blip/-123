# 猜數字遊戲 / Number Guessing Game

一個簡單有趣的命令行猜數字遊戲，使用 Python 編寫。  
A simple and fun command-line number guessing game written in Python.

## 遊戲規則 / How to Play

1. 電腦會隨機選擇一個 **1 到 100** 之間的整數。  
   The computer picks a random integer between **1 and 100**.
2. 你有 **10 次機會**猜出這個數字。  
   You have **10 attempts** to guess the number.
3. 每次猜測後，遊戲會提示：  
   After each guess, the game tells you:
   - 📉 **太低了！/ Too low!** — 你的猜測比答案小
   - 📈 **太高了！/ Too high!** — 你的猜測比答案大
   - 🎉 **正確！/ Correct!** — 猜對了！

## 功能 / Features

- ✅ 核心猜數字玩法（1–100，10 次機會）
- ✅ 即時高低反饋
- ✅ 連續多局遊玩
- ✅ 遊戲統計（勝場、敗場、平均嘗試次數）
- ✅ 完整錯誤處理（無效輸入檢查）

## 開始遊玩 / Getting Started

需要 Python 3.6 或以上版本 / Requires Python 3.6+.

```bash
python game.py
```

## 文件結構 / File Structure

```
.
├── game.py      # 遊戲主邏輯 / Main game logic
├── README.md    # 說明文件 / This file
└── .gitignore   # Python standard gitignore
```