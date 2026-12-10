# FuryVocab Podcast Episode 39: Your First Day at a New Job in English
from pk import part
SCENES = {
 "p39_hello": ("OFFICE", [("🪪", 460, 80, 130), ("💼", 700, 70, 110), ("☕", 650, 230, 90)], "wave", "FIRST DAY"),
 "p39_arrive": ("OFFICE", [("🚪", 460, 80, 130), ("🛎️", 690, 100, 110), ("🙋", 640, 240, 90)], "wave", "ARRIVING"),
 "p39_meet": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🤝", 460, 80, 130), ("📛", 690, 100, 110), ("💬", 640, 240, 90)], "speak", "NEW FACES"),
 "p39_where": ("OFFICE", [("🗺️", 460, 80, 130), ("🖨️", 690, 100, 110), ("🚻", 640, 240, 90)], "point", None),
 "p39_tasks": (("#FFF1E0", "#FFF9F2", "#E8C9A8"), [("📝", 460, 80, 130), ("💻", 690, 100, 110), ("❓", 640, 240, 90)], "think", "YOUR TASKS"),
 "p39_lunch": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🥪", 460, 80, 130), ("🍜", 690, 100, 110), ("😄", 640, 240, 90)], "yay", None),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p39_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. On my last first day, I waved at a coat rack.
F Did it wave back?
L No. Very cold team.
F Today we practice your first day at a new job, from the front door to lunch.
L You'll learn how to arrive, meet people, find things, ask about tasks and join the group.
F These phrases also work for a first day in a class or a club.
L When you hear your turn, pause and speak.
F Badge on. Let's go.
"""),
 part("arrive", "Part 1 · Arriving 🚪", "p39_arrive", """
F At the front desk, start with your name and the reason.
L Hi, I'm Leo. It's my first day.
F Great. Or add, I'm here to see Ms. Rivera.
L And she might say, have a seat. Someone will be right with you.
F Have a seat means please sit down. Right with you means very soon.
L If you're early, you can say, I'm a bit early, I'm happy to wait.
F That sounds relaxed. If there is a form, someone may ask, could you fill this out?
L Fill out means write the information in the spaces.
F They may also give you a badge or a pass.
L A pass opens doors. I once used mine on the fridge.
F Your boss may say, welcome aboard.
L That means welcome to the team. You're not on a ship.
F Answer with, thank you, I'm happy to be here.
L Or, I'm excited to get started.
F Your turn. Introduce yourself at the front desk. Hi, I'm. |p
L Clear and friendly. The coat rack is impressed.
"""),
 part("meet", "Part 2 · Meeting the Team 🤝", "p39_meet", """
F Now someone takes you around. Let me introduce you to the team.
L Introduce means help people meet.
F You can say, nice to meet you, I've heard a lot about this team.
L Only say that if you have heard something.
F Right. A safer one is, it's great to put a face to the name.
L That's for people you emailed before.
F Ask a simple question. What do you do here?
L Or, what are you working on at the moment?
F At the moment means now.
L And when you forget a name two seconds later?
F Be honest. Sorry, could you tell me your name again?
L Honest is good. Guessing is dangerous.
F If your name is hard to say, help people. It rhymes with, or, you can call me.
L And you can write it down on a sticky note.
F Your turn. Meet a new teammate. Nice to meet you. What. |p
L Excellent. One question, and you have a new friend.
"""),
 part("where", "Part 3 · Where Is Everything 🗺️", "p39_where", """
F On day one, nobody knows where anything is.
L Where's the restroom is the first big question.
F Politely, say, could you tell me where the restroom is?
L Notice the word order. Where the restroom is, not where is the restroom.
F Exactly. In a polite question, the verb goes to the end.
L Could you show me how the printer works?
F Good. Or, is there a place to keep my lunch?
L For the computer, you might need a password.
F You can ask, who should I contact about my login?
L Contact means call or write to. A login is your name and secret word for a system.
F If they explain fast, say, would you mind showing me once more?
L And write it down. Your memory is full on day one.
F Your turn. Ask about the coffee machine. Could you tell me. |p
L Perfect. Coffee is now possible.
"""),
 part("tasks", "Part 4 · Understanding Your Tasks 📝", "p39_tasks", """
F Next, your manager explains the work.
L A task is a piece of work you need to do.
F Ask for priority. What should I start with?
L Priority means the most important thing first.
F Ask for the time. When do you need it?
L And ask what good looks like. Is there an example I can follow?
F That's a smart question. It saves hours.
L To get the hang of it means learn how to do it.
F Give me a few days and I'll get the hang of it.
L You can also say, just to check, you'd like the list sorted by date?
F Repeat the task in your own words. It shows you listened.
L If you finish early, say, I've finished that. Is there anything else I can do?
F And if you're not sure, ask early. It's better than guessing all day.
L I guessed all day once. I organized the wrong cupboard.
F Your turn. Ask your manager what to start with. What. |p
L Great. Now you know where to begin.
"""),
 part("lunch", "Part 5 · Lunch and Going Home 🥪", "p39_lunch", """
F Lunch is where you really meet people.
L If someone says, do you want to join us, say yes if you can.
F Say, I'd love to, thanks for asking.
L If you can't, try, maybe next time, I brought something today.
F Small topics are best. Where did you work before? How long have you been here?
L How long have you been here uses have been because it started in the past and continues.
F Very good. At the end of the day, you can say, I'm heading off now.
L Head off means leave.
F Thanks for all your help today.
L And, see you tomorrow.
F Your turn. Accept a lunch invitation. I'd. |p
L Delicious answer.
"""),
 part("fix", "Quick Fixes 🔧", "p39_lunch", """
F Let's fix some first week mistakes.
L Number one. I am working here since Monday.
F Say, I've been working here since Monday.
L Because it started in the past and it's still happening.
F Number two. Can you explain me this?
L Say, can you explain this to me?
F Explain needs to before the person.
L Number three. I have a doubt.
F In many offices, I have a question sounds more natural.
L A doubt sounds like you don't believe something.
F Your turn. Ask someone to explain the schedule. Could you explain. |p
L Perfect. No doubts, only questions.
"""),
 part("practice", "Practice · The Whole First Morning 💼", "p39_meet", """
F Now listen to a whole morning. I'm a teammate, and Leo is new.
L Hi, I'm Leo. It's my first day.
F Welcome aboard. I'm Fury. Let me introduce you to the team.
L Thank you. I'm excited to get started.
F This is your desk. Your login is on the card.
L Great. Could you tell me where the printer is?
F Down the hall, next to the kitchen.
L And what should I start with?
F The welcome list. Read it, then send me your questions.
L When do you need them?
F By lunch is fine. Do you want to join us at noon?
L I'd love to, thanks for asking.
F Your turn. You're the new person. Say who you are. |p
L Ask where something is. |p
F Then ask about your first task. |p
L You're hired. Well, you were already hired. Still, very good.
"""),
 part("recap", "Review and Quiz 📝", "p39_hello", """
F Quiz time. Answer before Leo does.
F What does welcome aboard mean? |p
L Welcome to the team.
F What do we call writing information in the spaces on a form? |p
L Filling it out.
F What's a polite way to ask about the restroom? |p
L Could you tell me where the restroom is?
F What means learn how to do something? |p
L Get the hang of it.
F And what means leave? |p
L Head off.
F Brilliant. Your challenge is to introduce yourself in three sentences today.
L More work English is waiting at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm heading off to apologize to a coat rack.
"""),
]
VOCAB = [
 ("have a seat", "p39_arrive", "/hæv ə siːt/", "please sit down"),
 ("fill this out", "p39_arrive", "/fɪl ðɪs aʊt/", "write in the spaces"),
 ("welcome aboard", "p39_arrive", "/ˈwelkəm əˈbɔːrd/", "welcome to the team"),
 ("introduce", "p39_meet", "/ˌɪntrəˈduːs/", "help people meet"),
 ("at the moment", "p39_meet", "/æt ðə ˈmoʊmənt/", "now"),
 ("contact", "p39_where", "/ˈkɑːntækt/", "call or write to"),
 ("priority", "p39_tasks", "/praɪˈɔːrəti/", "most important thing first"),
 ("get the hang of it", "p39_tasks", "/ɡet ðə hæŋ əv ɪt/", "learn how to do it"),
 ("head off", "p39_lunch", "/hed ɔːf/", "leave"),
]
