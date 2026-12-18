# FuryVocab Podcast Episode 63: Ask for Help and Explain Problems at Work in English (ask politely, explain a problem, give a status, offer solutions, say thanks)
from pk import part
SCENES = {
 "p63_hello": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎧", 460, 80, 130), ("🙋", 690, 90, 110), ("🛠️", 640, 240, 90)], "wave", "ASK FOR HELP"),
 "p63_ask": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🤝", 460, 80, 130), ("💬", 690, 100, 110), ("🙏", 640, 240, 90)], "speak", "ASKING POLITELY"),
 "p63_problem": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("😬", 460, 80, 130), ("💻", 690, 100, 110), ("⚠️", 640, 240, 90)], "oops", "EXPLAIN A PROBLEM"),
 "p63_status": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("📊", 460, 80, 130), ("⏳", 690, 100, 110), ("✅", 640, 240, 90)], "think", "GIVE AN UPDATE"),
 "p63_fix": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("💡", 460, 80, 130), ("🔧", 690, 100, 110), ("🎉", 640, 240, 90)], "yay", "FIND A FIX"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p63_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I once asked for help with a spreadsheet and deleted it.
F That is not help.
L It was very fast, though.
F Today is work English for asking for help and explaining problems.
L Almost every job has a moment when something goes wrong.
F Your English has to be calm, clear and polite in that moment.
L A good message gets help in five minutes. A bad one gets silence.
F We will practice asking, explaining, giving an update and offering a fix.
L When you hear your turn, pause and speak.
F Let's solve some problems.
"""),
 part("ask", "Part 1 · Ask for Help Politely 🤝", "p63_ask", """
F First, how do you ask for help without sounding rude?
L Don't say, help me now. It sounds like an order.
F Say, do you have a moment? I could use some help.
L I could use some help is soft and natural.
F Or, would you mind taking a look at this?
L Would you mind plus ing is very polite.
F Taking a look means checking something quickly.
L Another one. Could you walk me through this?
F Walk me through means explain it step by step.
L And, I'm not sure how to start. Any tips?
F A tip is a small piece of useful advice.
L If you are shy, begin with, sorry to bother you.
F To bother someone means to interrupt them.
L Your turn. Ask a colleague for help with a report. Do you have a moment? |p
F Polite and short. Nice.
L Now ask them to explain a task step by step. Could you walk me through. |p
F Perfect.
"""),
 part("problem", "Part 2 · Explain the Problem Clearly ⚠️", "p63_problem", """
F Next, explain the problem. Keep it short and simple.
L Start with the facts. The file won't open.
F Won't open means it refuses to open.
L Or, the system keeps crashing.
F Crash means suddenly stop working.
L Say when it started. It started this morning.
F And what you already tried. I've already restarted the computer.
L Already tried is useful. It saves time.
F Then say what you need. I need access to the shared folder.
L Access means permission to enter or use something.
F A bad message says, it doesn't work. Nobody knows what to do.
L A good message says, the printer shows an error and I've already checked the paper.
F An error is a message that says something went wrong.
L Your turn. Say that your email won't send. It started an hour ago. |p
F Clear. Now say what you already tried. I've already. |p
L Great detective work.
"""),
 part("status", "Part 3 · Give a Status Update ⏳", "p63_status", """
F Sometimes you are late, or stuck. You need to say so early.
L I'm running a little behind on the report.
F Running behind means working slower than planned.
L I'm stuck on the last section.
F Stuck means unable to go further.
L I'll need a bit more time. Can I send it tomorrow morning?
F Always give a new time. People like a new time.
L Or, I'm on track, but there's one risk.
F On track means going as planned. A risk is a possible problem.
L I'll keep you posted.
F Keep you posted means tell you any news.
L Or, I'll let you know by noon.
F A deadline you give yourself shows you are responsible.
L Your turn. Say you are behind and ask for one more day. I'm running behind. |p
F Honest and calm. Good.
L Now say you are on track but there is one risk. I'm on track, but. |p
F Excellent.
"""),
 part("fix", "Part 4 · Offer a Solution 💡", "p63_fix", """
F Strong workers do not only bring problems. They bring ideas.
L Here is a pattern. The problem is this. One option is that.
F One option is to ask the supplier for a new date.
L Another option is to send half now and half later.
F Option means one possible choice.
L What do you think? gives the other person a voice.
F Or, would it help if I made a short list?
L Would it help if I plus past is a gentle offer.
F A workaround is a temporary way to avoid a problem.
L For now, I can use a workaround with a paper form.
F A workaround is not perfect, but it keeps work moving.
L And a backup is a spare copy, just in case.
F Your turn. Offer two options for a late delivery. One option is. |p
L Another option is. |p
F You sound like a manager.
"""),
 part("thanks", "Part 5 · Say Thank You Well 🙏", "p63_ask", """
F After someone helps you, thank them properly.
L Thanks so much. That really helped.
F Or, I really appreciate your time.
L Appreciate means feel thankful for.
F Specific thanks are better. Thanks, the tip about the shortcut saved me an hour.
L A shortcut is a faster way to do something.
F Later you can say, it worked. Problem solved.
L Closing the loop means telling the helper the result.
F Let me know if you ever need a hand.
L Need a hand means need help. A nice thing to offer back.
F Your turn. Thank a colleague for fixing a file. Thanks so much. |p
L Now offer help back. Let me know if you need a hand. |p
F Teamwork.
"""),
 part("practice", "Practice · A Real Work Chat 🎧", "p63_problem", """
F Now a short chat. I'm Sam from the office. Leo needs help.
L Hi Sam, do you have a moment? I could use some help.
F Sure. What's going on?
L The report file won't open. It started this morning, and I've already restarted my laptop.
F Hmm. Would you mind if I take a look?
L Please do. I'm a little behind, so I need it by noon.
F One option is to open the backup copy. Another is to ask IT.
L The backup is a good idea. Thanks so much. I really appreciate it.
F Your turn. You are Leo. Start by asking for a moment. |p
F Explain the file problem in one sentence. |p
L Now say what you already tried. |p
F And thank me. |p
L Smooth.
"""),
 part("fix_mistakes", "Quick Fixes 🔧", "p63_hello", """
F Let's fix some common mistakes.
L Number one. Help me, I have problem.
F Say, could you help me? I have a problem. Don't forget a.
L Number two. My computer is broken, fix it.
F Say, my computer isn't working. Could you take a look?
L Number three. I am late because I am busy. Sorry.
F Say, I'm running behind. I'll send it by noon.
L Your turn. Say sorry to bother you and ask for help. Sorry to bother you. |p
F Gentle.
"""),
 part("recap", "Review and Quiz 📝", "p63_hello", """
F Quiz time. Answer before Leo does.
F What means explain step by step? |p
L Walk me through.
F What means working slower than planned? |p
L Running behind.
F What is a temporary way to avoid a problem? |p
L A workaround.
F What means tell you any news? |p
L Keep you posted.
F What means going as planned? |p
L On track.
F Your challenge is to write one clear help message at work this week. Say what, when and what you tried.
L More work English is at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! If my computer breaks, I'll call Sam.
"""),
]
VOCAB = [
 ("walk me through", "p63_ask", "/wɔːk miː θruː/", "explain step by step"),
 ("bother", "p63_ask", "/ˈbɑːðər/", "interrupt someone"),
 ("crash", "p63_problem", "/kræʃ/", "suddenly stop working"),
 ("access", "p63_problem", "/ˈækses/", "permission to use"),
 ("running behind", "p63_status", "/ˈrʌnɪŋ bɪˈhaɪnd/", "slower than planned"),
 ("on track", "p63_status", "/ɑːn træk/", "going as planned"),
 ("option", "p63_fix", "/ˈɑːpʃən/", "one possible choice"),
 ("workaround", "p63_fix", "/ˈwɜːrkəraʊnd/", "temporary way around"),
 ("shortcut", "p63_ask", "/ˈʃɔːrtkʌt/", "a faster way"),
]
