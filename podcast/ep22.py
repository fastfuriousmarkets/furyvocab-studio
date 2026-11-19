# FuryVocab Weekend Special: 30 Day Speaking Challenge kickoff, five days done live with the listener
F, L = "Fury", "Leo"
SUN = ("#FFF4D6", "#FFFBEF", "#E8D3BE")
SCENES = {
 "c22_intro": (SUN, [("🔥", 450, 70, 140), ("🗓️", 690, 80, 120), ("🎙️", 640, 250, 80)], "wave", "30 DAY CHALLENGE"),
 "c22_how": ("ROOM", [("⏱️", 460, 80, 130), ("📱", 690, 100, 110), ("✅", 640, 250, 80)], "point", "5 MINUTES A DAY"),
 "c22_day1": (("#E6FAEC", "#F6FFF8", "#CFE8D6"), [("👋", 460, 80, 130), ("🙂", 690, 100, 110)], "wave", "DAY 1"),
 "c22_day2": ("ROOM", [("🛋️", 460, 90, 130), ("🪴", 690, 100, 110), ("🖼️", 640, 250, 80)], "point", "DAY 2"),
 "c22_day3": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("📖", 460, 80, 130), ("☔", 690, 100, 110)], "speak", "DAY 3"),
 "c22_day4": ("OFFICE", [("💭", 460, 80, 130), ("⚖️", 690, 100, 110)], "think", "DAY 4"),
 "c22_day5": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎙️", 460, 80, 130), ("🔊", 690, 100, 110), ("📈", 640, 250, 80)], "listen", "DAY 5"),
 "c22_tips": (SUN, [("🌱", 460, 80, 130), ("🏅", 690, 100, 110)], "yay", "KEEP GOING"),
 "c22_end": (SUN, [("🏆", 470, 60, 140), ("🎉", 690, 90, 110), ("⭐", 640, 250, 80)], "yay", "SEE YOU ON DAY 6"),
}

def task(key, title, intro, steps, models, outro):
    """One day: explain the task, listener tries it (pause), model answers, short feedback."""
    out = list(intro)
    for who, prompt in steps:
        out.append((who, prompt, "pause"))
    out += list(models) + list(outro)
    return (key, title, key, out)

PARTS = [
 ("intro", "Welcome to the 30 Day Speaking Challenge 🔥", "c22_intro", [
  (F, "Hi everyone, welcome to a weekend special on FuryVocab. I'm Fury."),
  (L, "And I'm Leo. Today is a little different, because today you are not only listening. Today you start speaking."),
  (F, "That's right. This episode is the kickoff of our thirty day speaking challenge, and you can join it right now, from wherever you are."),
  (L, "Fury, before we begin, let me say what a lot of learners feel. I understand English pretty well, but when I have to speak, my mind goes blank."),
  (F, "That feeling is so common. Most people study English by reading and listening, so their ears get strong, but their mouth never gets any practice."),
  (L, "So it's like going to the gym and only watching other people lift weights."),
  (F, "Exactly. You can watch a thousand videos, but your speaking muscles only grow when you actually use them, out loud, every single day."),
  (L, "And that's the idea of this challenge. Small speaking practice, every day, for thirty days."),
  (F, "Today we'll explain how it works, and then we'll do the first five days together, live, in this episode."),
  (L, "So get ready to talk. If you're on a bus or in a quiet office, that's okay. You can whisper, or say it in your head, and do it out loud later."),
  (F, "But if you can speak out loud right now, please do. It makes a huge difference."),
  (L, "Let's start with the rules."),
 ]),
 ("how", "How the Challenge Works ⏱️", "c22_how", [
  (F, "The rules are very simple. Rule number one, you speak English out loud for five minutes a day. Not one hour. Five minutes."),
  (L, "I love that, because five minutes is short enough that you can't really say, I'm too busy."),
  (F, "Right. You can do it while the kettle is boiling, while you walk to the bus stop, or right before you go to sleep."),
  (L, "Rule number two, every day has one small task. Today we'll show you tasks one to five."),
  (F, "Rule number three is the most important one. Done is better than perfect. You will make errors, and that is completely fine."),
  (L, "Nobody is grading you. The goal is not perfect grammar. The goal is to get comfortable hearing your own voice in English."),
  (F, "Rule number four, record yourself sometimes. Just your phone is enough. You don't need to share it with anyone."),
  (L, "And rule number five, keep a simple record. A tick on a piece of paper, a note on your phone, anything that shows, I did it today."),
  (F, "When you see a row of ticks, you won't want to break it. That little feeling is surprisingly powerful."),
  (L, "So, five minutes, one task, done is better than perfect, record sometimes, and keep a record."),
  (F, "Before each task, we'll warm up with one easy sentence, so your mouth is ready."),
  (L, "A warm up is like stretching before you run. It wakes up your voice."),
  (F, "Let's try one warm up right now. Repeat after me. Today, I'm going to speak English, and that's a great start.", "pause"),
  (L, "Again, a little louder this time. Today, I'm going to speak English, and that's a great start.", "pause"),
  (F, "Wonderful. You just spoke English. The challenge has officially begun."),
 ]),
 task("c22_day1", "Day 1 · Introduce Yourself in 3 Sentences 👋", [
  (F, "Day one. Introduce yourself in three sentences."),
  (L, "Only three? That sounds easy."),
  (F, "It is easy, and that's the point. Day one should feel like a win. Here's a simple formula."),
  (F, "Sentence one, your name and where you live. Sentence two, what you do. Sentence three, one thing you enjoy."),
  (L, "So, who you are, what you do, and what makes you happy."),
  (F, "Exactly. Let me give you my version first. Hi, I'm Fury. I live in a cozy little apartment in the city. I teach English online, and in my free time I love painting."),
  (L, "Here's mine. Hi, I'm Leo. I'm from a small town, but now I live near the coast. I work in sales, and I'm a huge fan of cooking spicy food."),
  (F, "Did you notice we didn't use any difficult words? Simple English, spoken clearly, sounds confident."),
  (L, "Now it's your turn. Take a breath and start with your name."),
 ], [
  (F, "Sentence one. Your name and where you live. Hi, I'm, and then your name.", ),
  (L, "Sentence two. What you do. I work as, or I'm a student at, or I'm studying.", ),
  (F, "Sentence three. One thing you enjoy. In my free time, I love.", ),
  (L, "Now all three sentences together, without stopping. Go.", ),
 ], [
  (F, "Great job. If you stopped in the middle, no problem. Try it one more time later today, and it will already feel smoother."),
  (L, "Here's a small upgrade for tomorrow. Add one detail to sentence three. Not just, I love cooking, but, I love cooking spicy noodles on the weekend."),
  (F, "One extra detail makes you sound more natural and more interesting."),
 ], [
  (L, "Day one, done. Give yourself that first tick."),
 ]),
 task("c22_day2", "Day 2 · Describe Your Room 🛋️", [
  (F, "Day two. Describe the room you're in right now, or your bedroom."),
  (L, "This is a great task, because the words are all around you. You just look and talk."),
  (F, "Here are some useful phrases. There is, there are, next to, on the left, on the right, in the corner, opposite."),
  (L, "And some describing words. It's small, it's bright, it's cozy, it's a bit messy."),
  (F, "Messy means not tidy. Things are everywhere."),
  (L, "That's my room right now, to tell the truth. A jacket on the chair, books on the floor."),
  (F, "Let me do a model. My room is small but bright. There's a big window on the left, and next to it there's a desk with my laptop. In the corner, there's a green plant that I forget to water."),
  (L, "Here's mine. My room is pretty cozy. There's a soft sofa opposite the door, and on the wall there's a map of the world. It's a bit messy at the moment, but I like it."),
  (F, "Your turn. Look around and describe what you see."),
 ], [
  (L, "Start with the size and the feeling. My room is, small, big, bright, cozy.", ),
  (F, "Now say where two things are. There's a, next to the, or in the corner there's a.", ),
  (L, "Say one thing you like about the room, and one thing you would change.", ),
  (F, "Now describe the whole room in four or five sentences. Take your time.", ),
 ], [
  (L, "Nice. If you didn't know a word, like the name of a piece of furniture, don't stop. Just say, a thing for, and explain it."),
  (F, "For example, a thing for hanging coats. That's a smart speaking skill. Real speakers explain around missing words all the time."),
  (L, "Then later, look up the word, and you'll remember it much better because you needed it."),
 ], [
  (F, "Day two, done. Two ticks already."),
 ]),
 task("c22_day3", "Day 3 · Tell a Story from Yesterday 📖", [
  (F, "Day three. Tell a short story about yesterday."),
  (L, "Now we need the past tense. Went, saw, ate, talked, felt."),
  (F, "And story words help a lot. First, then, after that, suddenly, in the end."),
  (L, "Plus one more really natural phrase, the other day. It means a few days ago, when you don't say the exact day."),
  (F, "Another great phrase is, it turned out. It turned out means, in the end, the real situation was."),
  (L, "Like, I thought the shop was closed, but it turned out it was open."),
  (F, "Let me tell a tiny story. Yesterday, I went to the market to buy fruit. First, I couldn't find my wallet. I looked everywhere. Then I checked my coat pocket, and it turned out it was there the whole time. In the end, I bought too many oranges."),
  (L, "That's so you, Fury. Here's mine. The other day, it started raining while I was walking home. I didn't have an umbrella, so I ran into a small café. Suddenly, I saw an old friend from school. We talked for an hour. It turned out the rain was a lucky thing."),
  (F, "Your turn. Think of one small thing that happened yesterday. It doesn't need to be exciting."),
 ], [
  (L, "Start with, yesterday, and where you went or what you did.", ),
  (F, "Add, then, or after that, and say what happened next.", ),
  (L, "Finish with, in the end, and how you felt.", ),
  (F, "Now tell the whole story from the beginning. Use first, then, and in the end.", ),
 ], [
  (L, "Well done. Stories are the heart of real conversation. When people ask, how was your weekend, they want a little story, not just, fine."),
  (F, "And here's a tip. If you're not sure about a past form, just keep going. Saying the story is more important than one perfect verb."),
 ], [
  (L, "Day three, done. You're building a real habit now."),
 ]),
 task("c22_day4", "Day 4 · Give Your Opinion 💭", [
  (F, "Day four. Give your opinion about a simple question."),
  (L, "This is where a lot of learners freeze, because they think they need a smart, perfect answer."),
  (F, "But a good opinion only needs three parts. Your opinion, one reason, and one example."),
  (L, "Some useful starters. I think, in my opinion, personally, to be fair, on the other hand."),
  (F, "To be fair means you want to be balanced and see the other side. On the other hand introduces the opposite idea."),
  (L, "Today's question is, is it better to live in a big city or a small town?"),
  (F, "My model. Personally, I think a big city is better for young people. The main reason is that there are more jobs and more things to do. For example, in my city I can take a class, see a concert, and meet friends from many countries in one week. To be fair, it's noisy and expensive."),
  (L, "And mine, the other side. In my opinion, a small town is a better place to live. The reason is that life is calmer and people know each other. For example, my neighbors back home always said hello and helped when I needed something. On the other hand, there aren't many jobs."),
  (F, "See? Neither of us gave a perfect answer. We just gave a clear opinion with a reason and an example."),
  (L, "Your turn. Big city or small town?"),
 ], [
  (F, "Give your opinion. Personally, I think, or in my opinion.", ),
  (L, "Now give one reason. The main reason is that.", ),
  (F, "Now one example from your life. For example.", ),
  (L, "Finally, show the other side. To be fair, or on the other hand.", ),
  (F, "Put it all together in one answer. Opinion, reason, example, other side.", ),
 ], [
  (L, "Excellent. This structure works in job interviews, in exams, and in everyday chats."),
  (F, "And the more you use it, the faster your brain finds the words."),
 ], [
  (F, "Day four, done. Only one more day in today's episode."),
 ]),
 task("c22_day5", "Day 5 · Record and Compare 🎙️", [
  (F, "Day five. Record yourself and compare."),
  (L, "This is the one people avoid, because nobody likes hearing their own voice."),
  (F, "I know. But it's also the task that helps the most. When you listen back, you hear things you never notice while speaking."),
  (L, "Here's how it works. Take your phone, press record, and repeat a short passage after us. Then play it back and compare it with our version."),
  (F, "Listen for three things. Speed, word stress, and filler words."),
  (L, "Filler words are sounds like, um, uh, like, you know. We all use them, but too many make you sound unsure."),
  (F, "Today's short passage is about this challenge. Listen first. I want to speak English with confidence. So every day, I practice for five minutes. Some days are easy, and some days are hard. But I keep going, because small steps add up."),
  (L, "Now press record on your phone, and say each sentence after us."),
 ], [
  (F, "I want to speak English with confidence.", ),
  (L, "So every day, I practice for five minutes.", ),
  (F, "Some days are easy, and some days are hard.", ),
  (L, "But I keep going, because small steps add up.", ),
  (F, "Now say the whole passage in one go, at a natural speed.", ),
 ], [
  (L, "Stop the recording and play it back. Compare it with what you heard."),
  (F, "Did you stress the important words, like confidence, every day, and keep going?"),
  (L, "Did you rush? Many learners speak too fast when they're nervous. Slower and clearer is better."),
  (F, "And count your filler words. Next week, try to use fewer."),
  (L, "Keep this first recording. In thirty days, record the same passage again. You'll be surprised how different you sound."),
 ], [
  (F, "Day five, done. That's five days in one episode. Amazing work."),
 ]),
 ("tips", "Tips to Keep Going 🌱", "c22_tips", [
  (L, "Now the real challenge starts. Doing five days with us is one thing. Doing it alone on a busy Tuesday is another."),
  (F, "True. So here are our best tips to stick with it."),
  (L, "Tip one. Attach it to something you already do every day. For example, speak for five minutes while you make breakfast."),
  (F, "Tip two. Lower the bar on bad days. If you're tired, just do one minute. One minute still counts, and it keeps your row of ticks alive."),
  (L, "Tip three. Celebrate small wins. The first time you speak for five minutes without stopping, that's a big deal. Notice it."),
  (F, "Tip four. If you slip up and miss a day, don't quit. Missing one day is normal. Missing two days in a row is where habits break. So just come back tomorrow."),
  (L, "Slip up means make a small mistake. I really like that idea. Never miss twice."),
  (F, "Tip five. Find a speaking buddy. A friend, a family member, or someone in our comments. Tell each other, I did my five minutes today."),
  (L, "And tip six, have fun with it. Talk to your cat in English, describe your dinner, narrate your walk like a nature documentary."),
  (F, "Leo does that. I've heard him. Here we see the wild Leo, searching for snacks in the kitchen."),
  (L, "It works. Don't judge me."),
  (F, "One more time, the most important rule. Done is better than perfect. Can you say it with us?"),
  (L, "Done is better than perfect.", "pause"),
  (F, "And one more. Small steps add up.", "pause"),
 ]),
 ("recap", "Join the Challenge 🏆", "c22_end", [
  (L, "Let's review today's key phrases. Out loud, warm up, cozy, messy, the other day, it turned out."),
  (F, "To be fair, on the other hand, filler words, stick with it, slip up, and small wins."),
  (L, "Quiz time. Question one. What three parts does a good opinion need?"),
  (F, "Question two. Your friend missed one day of practice and wants to quit. What do you tell them?"),
  (L, "Write your answers in the comments, and tell us what day you're on. We read every comment."),
  (F, "Your challenge this week is the challenge itself. Do days one to five again, alone, one each day."),
  (L, "And if you want the full thirty days with a new task every day, visit our website, english dot fast furious markets dot com."),
  (F, "Join the thirty day challenge there. You can also train your pronunciation with IPA sounds and real audio, practice with shadowing passages, and review new phrases with smart review."),
  (L, "And if you want to know your starting level, take the level test first. It's a great way to see your progress at the end."),
  (F, "Remember, there's a new Short on the channel every morning and every evening, so you always have something to practice."),
  (L, "Thanks for speaking with us today. You did more than listen. You spoke."),
  (F, "See you tomorrow for another weekend special. Bye!"),
  (L, "Bye!"),
 ]),
]
VOCAB = [
 ("out loud", "c22_intro", "/aʊt laʊd/", "speaking so people can hear, not in your head"),
 ("warm up", "c22_how", "/ˈwɔːrm ʌp/", "a short easy exercise before the main task"),
 ("cozy", "c22_day1", "/ˈkoʊzi/", "warm, small and comfortable"),
 ("messy", "c22_day2", "/ˈmesi/", "not tidy, things are everywhere"),
 ("in the corner", "c22_day2", "/ɪn ðə ˈkɔːrnɚ/", "where two walls meet"),
 ("the other day", "c22_day3", "/ði ˈʌðɚ deɪ/", "a few days ago"),
 ("turned out", "c22_day3", "/tɝːnd aʊt/", "in the end, the real situation was"),
 ("to be fair", "c22_day4", "/tə bi fer/", "to be balanced and see the other side"),
 ("filler words", "c22_day5", "/ˈfɪlɚ wɝːdz/", "sounds like um and uh that fill silence"),
 ("play it back", "c22_day5", "/pleɪ ɪt bæk/", "listen to a recording again"),
 ("slip up", "c22_tips", "/ˈslɪp ʌp/", "make a small mistake"),
 ("small wins", "c22_tips", "/smɔːl wɪnz/", "little successes that keep you going"),
 ("add up", "c22_day5", "/æd ʌp/", "grow into something big over time"),
]
