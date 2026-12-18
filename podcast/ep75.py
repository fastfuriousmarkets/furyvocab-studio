# FuryVocab Podcast Episode 75: Computer and Phone Problems in English (describe, ask for help, try fixes, get support)
from pk import part
SCENES = {
 "p75_hello": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("💻", 460, 80, 130), ("📱", 690, 90, 110), ("🙂", 640, 240, 90)], "wave", "TECH PROBLEMS"),
 "p75_describe": (("#E8F1FF", "#F7FAFF", "#CFD8E3"), [("🐢", 460, 80, 130), ("⚠️", 690, 100, 110), ("🖥️", 640, 240, 90)], "oops", "WHAT'S WRONG?"),
 "p75_help": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🙋", 460, 80, 130), ("🧑‍💻", 690, 100, 110), ("❓", 640, 240, 90)], "think", "ASK FOR HELP"),
 "p75_fix": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🔁", 460, 80, 130), ("🔌", 690, 100, 110), ("🛠️", 640, 240, 90)], "point", "TRY A FIX"),
 "p75_support": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("📞", 460, 80, 130), ("🎧", 690, 100, 110), ("🎫", 640, 240, 90)], "speak", "CALL SUPPORT"),
 "p75_safe": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🔒", 460, 80, 130), ("💾", 690, 100, 110), ("✅", 640, 240, 90)], "yay", "STAY SAFE"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p75_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. My laptop is broken. I mean, it's not on. I mean, I forgot to charge it.
F That happens. Today we talk about computer and phone problems in English.
L Tech problems happen every day, at home and at work.
F You'll learn how to describe the problem, ask for help, try simple fixes, call support and stay safe.
L When I hear my turn, I pause and say it out loud.
F Let's turn it on.
"""),
 part("describe", "Part 1 · What's Wrong? ⚠️", "p75_describe", """
F First, say what the problem is. Not just, it's broken.
L My laptop is really slow today.
F Slow is clear. Good.
L My screen froze.
F Froze means it stopped moving. You can't click anything.
L The app keeps crashing.
F Crashing means it closes by itself. Keeps means again and again.
L My phone won't turn on.
F Won't means it refuses to do it.
L I can't connect to the wifi.
F Connect means join the network.
L I get an error message.
F An error message is a warning on the screen.
L Your turn. Describe a tech problem you had. My laptop. |p
F Clear. Now someone can help you.
"""),
 part("help", "Part 2 · Ask for Help 🙋", "p75_help", """
F Next, ask for help. At work, ask a colleague or the IT team.
L Sorry to bother you. Do you have a minute?
F A polite start. Then explain.
L I can't log in to my email.
F Log in means enter your name and password.
L Could you take a look?
F Take a look means check it.
L When did it start?
F Good question to answer. It started this morning.
L Did you change anything?
F I installed an update yesterday.
L Install means put a program on your computer.
F Your turn. Ask a colleague for help. Sorry to bother you. |p
L Polite and quick. They'll come over.
"""),
 part("fix", "Part 3 · Try a Fix 🔁", "p75_fix", """
F Many problems have easy fixes. Let's say them in English.
L Have you tried turning it off and on again?
F The most famous tech question in the world.
L Restart means turn it off and on again.
F Is it plugged in?
L Plugged in means connected to power.
F Try closing the app and opening it again.
L Clear the cache.
F The cache is saved data that can slow things down.
L Update the app.
F Update means get the newest version.
L It works now!
F Great. Or, it still doesn't work.
L Your turn. Suggest a fix to a friend. Have you tried. |p
F Good advice. Simple first.
"""),
 part("support", "Part 4 · Call Support 📞", "p75_support", """
F Sometimes you need to call support. Support is the help team of a company.
L Hi, I'm calling about a problem with my account.
F I'm calling about tells them the topic fast.
L Can I have your account number, please?
F Always have it ready.
L Could you walk me through it?
F Walk me through means explain it step by step.
L Okay, I'm clicking settings now.
F Say what you see. That helps them.
L It says, password expired.
F Expired means it's too old and doesn't work now.
L Can you send me a reset link?
F A reset link helps you make a new password.
L Your turn. Start a support call. Hi, I'm calling about. |p
F Clear and calm. Support will love you.
"""),
 part("safe", "Part 5 · Stay Safe 🔒", "p75_safe", """
F Last part. Tech safety in English.
L Never share your password.
F Not even with your best friend.
L Back up your files.
F Back up means save a copy in another place.
L Watch out for strange links.
F Watch out means be careful.
L I got an email that says, you won a phone, click here.
F That's a scam. A scam is a trick to steal money or data.
L Use two step verification.
F That means you need a code too, not just a password.
L Your turn. Give one safety tip. Never. |p
F Smart. Your data is safe.
"""),
 part("practice", "Practice · Fix It Together 🎧", "p75_hello", """
F Now a full conversation. Leo asks, I answer.
L Sorry to bother you. Do you have a minute?
F Sure. What's wrong?
L My screen froze and the app keeps crashing.
F Have you tried restarting it?
L Yes, but it still doesn't work.
F Then update the app, and back up your files first.
L Your turn. Describe your problem. My screen. |p
F Now ask for help. Could you take a look? |p
F Now suggest a fix. Have you tried. |p
L Wonderful. And I charged my laptop.
"""),
 part("recap", "Wrap Up and Quiz 📝", "p75_hello", """
F Let's review. What does froze mean? |p
L It stopped moving.
F What does crashing mean? |p
L It closes by itself.
F What does restart mean? |p
L Turn it off and on again.
F What does walk me through mean? |p
L Explain it step by step.
F What does back up mean? |p
L Save a copy in another place.
F What is a scam? |p
L A trick to steal money or data.
F Excellent. Your challenge is to describe one tech problem in English this week.
L Tech words with real audio are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to turn it off and on again.
"""),
]
VOCAB = [
 ("froze", "p75_describe", "/froʊz/", "stopped moving"),
 ("crash", "p75_describe", "/kræʃ/", "close by itself"),
 ("log in", "p75_help", "/lɔːɡ ɪn/", "enter name and password"),
 ("restart", "p75_fix", "/ˌriːˈstɑːrt/", "turn off and on again"),
 ("update", "p75_fix", "/ˌʌpˈdeɪt/", "get the newest version"),
 ("walk me through", "p75_support", "/wɔːk mi θruː/", "explain step by step"),
 ("back up", "p75_safe", "/bæk ʌp/", "save a copy"),
 ("scam", "p75_safe", "/skæm/", "a trick to steal"),
]
