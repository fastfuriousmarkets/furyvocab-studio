# FuryVocab Podcast Episode 52: Small Talk With Colleagues in English (coffee break, weekend chat, lunch, work and goodbyes)
from pk import part
SCENES = {
 "p52_hello": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎧", 460, 80, 130), ("☕", 690, 90, 110), ("💬", 640, 240, 90)], "wave", "OFFICE SMALL TALK"),
 "p52_coffee": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("☕", 460, 80, 130), ("🗓️", 690, 100, 110), ("🙂", 640, 240, 90)], "speak", "COFFEE BREAK"),
 "p52_lunch": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🥪", 460, 80, 130), ("🍜", 690, 100, 110), ("🪑", 640, 240, 90)], "yay", "LUNCH CHAT"),
 "p52_work": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("💻", 460, 80, 130), ("📑", 690, 100, 110), ("⏳", 640, 240, 90)], "think", "ABOUT WORK"),
 "p52_bye": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("👋", 460, 80, 130), ("🚪", 690, 100, 110), ("🌙", 640, 240, 90)], "wave", "HEADING HOME"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p52_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I'm very good at small talk with the printer.
F The printer doesn't answer.
L That's why it's easy.
F Today we practice small talk with colleagues.
L In the kitchen, in the elevator, at lunch and at the end of the day.
F Small talk means light, friendly chat about simple things.
L It builds trust before the big meetings.
F When you hear your turn, pause and speak.
L Let's grab a coffee and start.
"""),
 part("coffee", "Part 1 · Coffee Break Chat ☕", "p52_coffee", """
F The first small talk is usually at the coffee machine.
L Morning! How was your weekend?
F A short answer is fine. Pretty good, thanks. How about you?
L How about you gives the question back.
F Did you do anything fun?
L Not much, I just relaxed at home.
F Relaxed means rested and did nothing stressful.
L Or, I caught up on some sleep.
F Caught up on means did something you missed before.
L Did you have a good break? is perfect after a holiday.
F Say, yes, it was lovely and quiet.
L Quiet is a nice word for no plans at all.
F Your turn. Ask a colleague about the weekend. How was your. |p
L Friendly. The coffee machine approves.
"""),
 part("compliment", "Part 2 · Friendly Compliments 😊", "p52_coffee", """
F Compliments start good conversations.
L I love your jacket. Where did you get it?
F Compliment things, not bodies.
L That's a great presentation. I learned a lot.
F Learned a lot is a strong, honest phrase.
L You're so organized. How do you do it?
F Organized means you plan things well.
L To receive a compliment, say, thank you, that's kind of you.
F Don't say, no, no, it's nothing.
L It's okay to just say thank you.
F Your turn. Compliment a colleague's work. I really liked. |p
L Warm and professional.
"""),
 part("lunch", "Part 3 · Lunch Talk 🥪", "p52_lunch", """
F Lunch is the best small talk time.
L Do you want to grab lunch together?
F Grab means get quickly.
L Where do you usually eat?
F There's a good noodle place around the corner.
L Around the corner means very near.
F What are you having? I'm having the chicken salad.
L Is it any good? Not bad, a bit expensive.
F Not bad means quite good.
L Do you bring your own lunch or buy it?
F I usually bring leftovers.
L Leftovers means food from yesterday's dinner.
F Your turn. Invite a colleague to lunch. Do you want to. |p
L Smooth. Now we need a table.
"""),
 part("work", "Part 4 · Talking About Work 💻", "p52_work", """
F Colleagues also share how the day is going.
L How's your day going so far?
F Busy, but good. And yours?
L Busy means a lot to do.
F I'm swamped today.
L Swamped means too much work at once.
F What are you working on at the moment?
L I'm preparing a report for Friday.
F Do you need a hand?
L A hand means help. Do you need a hand is a lovely offer.
F Don't say, what's wrong with you? Say, you look tired. Is everything okay?
L That's caring, not rude.
F Your turn. Say what you're working on. I'm working on. |p
L Good. Your boss would be proud.
"""),
 part("bye", "Part 5 · Saying Goodbye 👋", "p52_bye", """
F At the end of the day, keep it light.
L Have a good evening!
F See you tomorrow.
L Any plans tonight?
F Just dinner and a movie. You?
L I'm heading home. Heading home means going home.
F Take care. Enjoy your weekend.
L You too. Don't work too hard.
F Say, see you on Monday, if it's Friday.
L If it's Friday, say, have a great weekend.
F Your turn. Say goodbye to your colleague. Have a. |p
L Perfect. The elevator door opens for you.
"""),
 part("fix", "Quick Fixes 🔧", "p52_hello", """
F Let's fix some small talk mistakes.
L Number one. How old are you?
F Skip personal questions about age or money.
L Say, did you have a good weekend?
F Number two. I'm fine, thanks. And you? every single day.
L Try a new one. Not bad, how about you?
F Number three. Silence after a question.
L Add a follow up. Oh, nice. Where did you go?
F A follow up is a second question about the same thing.
L Your turn. Ask a follow up about a trip. Oh nice. |p
F Great. That keeps the chat alive.
"""),
 part("practice", "Practice · Elevator Chat 🎧", "p52_hello", """
F Now a full chat. I'm the colleague. Leo is new.
F Morning, Leo! How's your first week going?
L Pretty good, thanks. Everyone is very friendly.
F That's great. Have you found a good lunch spot yet?
L Not yet. Any recommendations?
F There's a noodle place around the corner. I'll show you today.
L That would be great. Thank you.
F Your turn. You're Leo. Say how your week is going. |p
L Ask a colleague for a lunch spot. |p
F Thank them. |p
L Excellent. You now know the whole office.
"""),
 part("recap", "Review and Quiz 📝", "p52_hello", """
F Quiz time. Answer before Leo does.
F What do you say to return a question? |p
L How about you?
F What means too much work at once? |p
L Swamped.
F What's food from yesterday's dinner? |p
L Leftovers.
F What does do you need a hand mean? |p
L Do you need help.
F What's a second question about the same thing? |p
L A follow up.
F Excellent. Your challenge is to start one small talk today.
L Work English and more practice are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to say hello to the printer.
"""),
]
VOCAB = [
 ("small talk", "p52_hello", "/ˈsmɔːl tɔːk/", "light friendly chat"),
 ("caught up on", "p52_coffee", "/kɔːt ʌp ɑːn/", "did what was missed"),
 ("organized", "p52_coffee", "/ˈɔːrɡənaɪzd/", "plans things well"),
 ("leftovers", "p52_lunch", "/ˈleftoʊvərz/", "yesterday's food"),
 ("swamped", "p52_work", "/swɑːmpt/", "too much work"),
 ("a hand", "p52_work", "/ə hænd/", "help"),
 ("heading home", "p52_bye", "/ˈhedɪŋ hoʊm/", "going home"),
 ("follow up", "p52_hello", "/ˈfɑːloʊ ʌp/", "second question"),
]
