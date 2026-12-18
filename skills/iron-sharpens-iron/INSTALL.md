# Install Iron Sharpens Iron

Iron Sharpens Iron is an AI skill that runs the 30-minute weekly accountability framework with you: Before Week One, then Prepare, Discuss, and Commit every week. It works with one partner or with a group of three to five.

It's built on the open Agent Skills standard (agentskills.io), so the same folder works in any AI assistant that supports skills. If yours doesn't, there's a way to run it in any AI chat at the end of this page.

Your partner doesn't need the skill. If they'd rather use paper, send them the guide PDF in the `assets` folder, and the worksheet to print.

## What's in the folder

- `SKILL.md`: the instructions the AI follows.
- `references/`: the full guide, the follow-up questions, group mode, the log rules, and the research note.
- `assets/`: the blank log, the cards and run sheets, the guide as a PDF, and the printable, fillable worksheet with its answer template and builder.
- `INSTALL.md`: this page.

Upload the zip file as it is. Don't unzip it first, unless you're using the "Any AI chat" route below.

## Claude

1. In **Settings**, open **Capabilities** and turn on **Code execution and file creation**. Skills need it, even though this one runs no code.
2. Go to **Customize**, then **Skills**.
3. Click **+**, then **Create skill**, then **Upload a skill**, and choose the zip file.
4. Start a new chat and say: "Let's set up Iron Sharpens Iron."

## ChatGPT

1. In the sidebar, open **Plugins**, then the **Skills** tab.
2. Choose **Create**, then **Upload from your computer**, and choose the zip file. ChatGPT checks uploaded skills before they're ready to use.
3. Start a new chat and say: "Let's set up Iron Sharpens Iron."

Skills aren't on every ChatGPT plan. If you don't see them, use "A custom assistant" below.

## Gemini

1. Open Gemini's skills, then create a skill by uploading the zip file, the folder, or `SKILL.md`.
2. Start a new chat and say: "Let's set up Iron Sharpens Iron."

## Other tools that support Agent Skills

Unzip the file and copy the whole `iron-sharpens-iron` folder into that tool's skills folder. Keep the folder name as it is, because the standard requires it to match the skill's name.

## A custom assistant (a custom GPT, a Gem, or a project)

Use this route when your assistant lets you save instructions and knowledge files but doesn't support skills.

1. Unzip the file.
2. Create a new custom assistant or project.
3. Paste this into its instructions:

```
You run Iron Sharpens Iron, a weekly accountability framework created by
Dusty Holcomb of Arcqus Group. Your full instructions are in the knowledge
file SKILL.md. Read SKILL.md at the start of every conversation and follow
it exactly. Read the other knowledge files when SKILL.md tells you to, and
find them by file name. Ask one question at a time.
```

4. Upload these as its knowledge files: `SKILL.md`, every file in `references/`, and every file in `assets/`.
5. Start a chat and say: "Let's set up Iron Sharpens Iron."

## Any AI chat

1. Unzip the file.
2. Start a new chat and attach `SKILL.md`, every file in `references/`, and `assets/log-template.md` and `assets/cards.md`.
3. Paste this message:

```
Please read SKILL.md and follow it exactly to run Iron Sharpens Iron with
me. Use the other files I attached when SKILL.md tells you to. Ask me one
question at a time.
```

Each week, start a new chat the same way and attach your log too.

## Your log

After every session, the AI hands you an updated log, either as a file or as text to copy. Save it somewhere you'll find it, and bring it to your next session. The log is how each week's call follows up on exactly what you committed to, even if your AI doesn't remember past conversations.

## Privacy

Your answers stay in your own AI account. You decide what goes on the prep card or commitment card you send your partner.

## If a menu looks different

AI apps rename their menus often. If a step above doesn't match what you see, look for **Skills**, or for a place to upload files and save instructions.

---

Iron Sharpens Iron was created by Dusty Holcomb, founder of Arcqus Group. linkedin.com/in/dustyholcomb

Free to use and share. Not for resale. © 2026 Arcqus Group.
