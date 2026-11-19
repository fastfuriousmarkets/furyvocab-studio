# FuryVocab Weekend Special: English Level Test, find your level A1 to C1 in one episode
F, L = "Fury", "Leo"
TEST = ("#EAF0FF", "#F7F9FF", "#D5DCEF")
SCENES = {
 "t_intro": (TEST, [("📝", 450, 70, 140), ("🎯", 690, 80, 120), ("⭐", 640, 250, 80)], "wave", "LEVEL TEST"),
 "t_a1": (("#E6FAEC", "#F6FFF8", "#CFE8D6"), [("🌱", 460, 80, 130), ("👋", 690, 100, 110)], "yay", "LEVEL A1"),
 "t_a2": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🚆", 460, 80, 130), ("🍜", 690, 100, 110)], "point", "LEVEL A2"),
 "t_b1": ("ROOM", [("🏠", 460, 80, 130), ("🎓", 690, 100, 110)], "think", "LEVEL B1"),
 "t_b2": ("OFFICE", [("💼", 460, 80, 130), ("📱", 690, 100, 110)], "listen", "LEVEL B2"),
 "t_c1": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🧠", 460, 80, 130), ("🎩", 690, 100, 110)], "speak", "LEVEL C1"),
 "t_score": (TEST, [("🏆", 470, 60, 140), ("📊", 690, 90, 110), ("🎉", 640, 250, 80)], "yay", "YOUR SCORE"),
}

def ch(n, setup, turn, reveal, explain):
    """One challenge: setup lines, the listener's turn (pause), the answer, the explanation."""
    out = [(L, f"Question {n}.")] + list(setup)
    out.append((turn[0], turn[1], "pause"))
    out += list(reveal) + list(explain)
    return out

def level(key, title, intro, qs, outro):
    out = list(intro)
    for q in qs:
        out += q
    out += list(outro)
    return (key, title, key, out)

PARTS = [
 ("intro", "Find Your English Level 🎯", "t_intro", [
  (F, "Hi everyone, welcome to a weekend special on FuryVocab. I'm Fury."),
  (L, "And I'm Leo. Today we're turning the podcast into a test. A fun one, I promise."),
  (F, "We'll climb five levels together: A1, A2, B1, B2 and C1."),
  (L, "These are the levels many schools and courses use, from beginner all the way to advanced."),
  (F, "Each level has four questions. Some are listening, some are speaking, and some ask you to pick the most natural reply."),
  (L, "When you see Your turn on the screen, answer out loud in the pause. Really say it. Your mouth needs the practice too."),
  (F, "Then we reveal the answer and explain it in simple words."),
  (L, "Give yourself one point for every correct answer. There are twenty questions, so the top score is twenty."),
  (F, "Grab a piece of paper, or just count on your fingers."),
  (L, "And please don't stress. This is a quick check for fun, not an official exam."),
  (F, "If a level feels hard, that's great news. It shows you exactly what to study next."),
  (L, "Ready? Let's start at the bottom of the mountain."),
 ]),
 level("t_a1", "Level A1 · First Steps 🌱", [
  (F, "Level A1. These are the first things you learn in English: greetings, simple facts, and numbers."),
  (L, "If you get all four, you're warmed up. Let's go."),
 ], [
  ch(1, [(L, "Choose the natural reply."), (F, "Someone says: Nice to meet you. Is the best reply A, Nice to meet you too, or B, Yes, I meet you?")],
     (F, "Your turn. Say the best reply out loud."),
     [(L, "The answer is A. Nice to meet you too.")],
     [(F, "Just add the little word too at the end. It means the same feeling goes back to the other person.")]),
  ch(2, [(L, "Fill the gap."), (F, "She blank a teacher. Is it, She is a teacher, or, She are a teacher?")],
     (F, "Your turn. Say the full sentence."),
     [(L, "She is a teacher.")],
     [(F, "With he, she and it, we use is. With you, we and they, we use are.")]),
  ch(3, [(L, "Listening. Listen to Fury, then answer my question."), (F, "I have two brothers and one sister."), (L, "How many siblings does Fury have?")],
     (L, "Your turn. Say the number."),
     [(F, "Three! Two brothers plus one sister.")],
     [(L, "Siblings is a useful word. It means your brothers and sisters together.")]),
  ch(4, [(L, "Say it better."), (F, "A learner says: I have twenty years. That's a direct translation from many languages. How do we say our age in English?")],
     (F, "Your turn. Say your age the English way."),
     [(L, "I'm twenty years old. Or simply, I'm twenty.")],
     [(F, "In English, you are your age. You don't have it.")]),
 ], [
  (F, "End of level A1. How many points so far? Four out of four is perfect."),
  (L, "Keep that number in your head. Now we climb."),
 ]),
 level("t_a2", "Level A2 · Everyday Life 🚆", [
  (F, "Level A2. Now we talk about yesterday, plans with friends, and time."),
  (L, "This is the English of daily life. Four more questions."),
 ], [
  ch(5, [(L, "Fill the gap."), (F, "Yesterday I blank to the market. Is it go, goed, or went?")],
     (F, "Your turn. Say the full sentence."),
     [(L, "Yesterday I went to the market.")],
     [(F, "Go is irregular. The past form is went. Goed is a very common slip, so don't feel bad if you said it.")]),
  ch(6, [(L, "Choose the natural reply."), (F, "Your friend says: Want to grab lunch? Is the best reply A, Sure, sounds good, or B, Yes, I want to grab?")],
     (F, "Your turn. Say the best reply."),
     [(L, "A. Sure, sounds good!")],
     [(F, "Grab lunch means have a quick lunch together. And sounds good is the easiest way to say yes to a plan.")]),
  ch(7, [(L, "Listening. What time does the train leave?"), (F, "The train leaves at a quarter past eight.")],
     (L, "Your turn. Say the time in numbers."),
     [(F, "Eight fifteen. A quarter past eight means fifteen minutes after eight.")],
     [(L, "And a quarter to eight means fifteen minutes before eight. So seven forty five.")]),
  ch(8, [(L, "Say it better."), (F, "A learner says: I very like music. What's the natural way?")],
     (F, "Your turn. Fix the sentence."),
     [(L, "I really like music. Or, I like music a lot.")],
     [(F, "Very goes before adjectives, like very happy. With verbs like like and love, use really or a lot.")]),
 ], [
  (F, "That's level A2 done. Add up your points. Eight out of eight so far is amazing."),
  (L, "From here, the questions start to sound like real conversations."),
 ]),
 level("t_b1", "Level B1 · Real Conversations 🏠", [
  (F, "Level B1. This is the level where you can handle most everyday situations."),
  (L, "We'll test tenses, feelings, and how to react to good news."),
 ], [
  ch(9, [(L, "Fill the gap."), (F, "I blank in this city for five years, and I still love it. Is it, I live, or, I have lived?")],
     (F, "Your turn. Say the full sentence."),
     [(L, "I have lived in this city for five years.")],
     [(F, "Something started in the past and is still true now? Use have plus the past participle. I've lived, I've worked, I've known.")]),
  ch(10, [(L, "Listening. Is Fury going out tonight?"), (F, "Thanks, but I'd rather stay in tonight. I'm completely worn out.")],
     (L, "Your turn. Yes or no? And why?"),
     [(F, "No. She wants to stay in, because she's worn out.")],
     [(L, "Stay in means stay at home. Worn out means very, very tired. Two great phrases for your weekend.")]),
  ch(11, [(L, "Choose the natural reply."), (F, "Your friend says: I passed my driving test! Is the best reply A, Well done! That's amazing, or B, Okay. And then?")],
     (F, "Your turn. React to the good news."),
     [(L, "A. Well done! That's amazing!")],
     [(F, "When someone shares good news, show energy. Well done, congratulations, or I'm so happy for you.")]),
  ch(12, [(L, "Say it better."), (F, "A learner says: If I will have time, I will call you. Can you fix it?")],
     (F, "Your turn. Say the correct sentence."),
     [(L, "If I have time, I'll call you.")],
     [(F, "After if, talking about the future, we use the present. If it rains, if I have time, if you need help.")]),
 ], [
  (F, "Level B1 finished. Twelve questions in. Ten or more? You're doing really well."),
  (L, "Take a breath. B2 is where it gets interesting."),
 ]),
 level("t_b2", "Level B2 · Work and Opinions 💼", [
  (F, "Level B2. Here you need phrasal verbs, hidden meaning, and polite ways to disagree."),
  (L, "This is the English of meetings, debates and long chats with friends."),
 ], [
  ch(13, [(L, "Fill the gap."), (F, "The meeting was blank because the manager was sick. Is it called off, or called out?")],
     (F, "Your turn. Say the full sentence."),
     [(L, "The meeting was called off.")],
     [(F, "Call off means cancel. You can call off a meeting, a match, or even a wedding.")]),
  ch(14, [(L, "Listening between the lines. How does Fury feel about her new phone?"), (F, "Sure, it's fast. But for that price, I expected a lot more.")],
     (L, "Your turn. Happy or disappointed?"),
     [(F, "Disappointed. The word but changes everything.")],
     [(L, "For that price means it was expensive. At B2, you listen for words like but, though and actually. They carry the real message.")]),
  ch(15, [(L, "Choose the natural reply. You want to disagree politely."), (F, "Someone says: Working from home is a waste of time. Is the best reply A, You're wrong, or B, I see where you're coming from, but I think it depends on the person?")],
     (F, "Your turn. Disagree politely."),
     [(L, "B. I see where you're coming from, but I think it depends on the person.")],
     [(F, "I see where you're coming from shows respect first. Then but brings your own opinion. Strong, but friendly.")]),
  ch(16, [(L, "Say it better."), (F, "A learner says: Despite of the rain, we went hiking. Something is extra. What is it?")],
     (F, "Your turn. Say the correct sentence."),
     [(L, "Despite the rain, we went hiking.")],
     [(F, "Despite never takes of. But in spite of does. Despite the rain, or in spite of the rain.")]),
 ], [
  (F, "Level B2 complete. Sixteen questions. If you're above thirteen, you're seriously strong."),
  (L, "One level left. The final boss. C1."),
 ]),
 level("t_c1", "Level C1 · Advanced Nuance 🧠", [
  (F, "Level C1. This is about idioms, tone and sounding professional."),
  (L, "Even many fluent speakers find these tricky. Have fun with it."),
 ], [
  ch(17, [(L, "Idiom check."), (F, "Your boss says: Let's not beat around the bush. What does she want?")],
     (F, "Your turn. Explain it in your own words."),
     [(L, "She wants everyone to speak directly and get to the main point.")],
     [(F, "Beat around the bush means avoid saying the important thing. So, let's not do that. Let's be direct.")]),
  ch(18, [(L, "Listening for tone. Is Fury happy about this?"), (F, "Oh great. Another meeting that could have been an email.")],
     (L, "Your turn. Happy or annoyed?"),
     [(F, "Annoyed! That's sarcasm.")],
     [(L, "Oh great, said in a flat voice, means the opposite. And could have been an email means the meeting wasn't needed. Very common at work.")]),
  ch(19, [(L, "Meaning check."), (F, "I hardly know him. Does this mean I know him very well, or I barely know him?")],
     (F, "Your turn. Choose and explain."),
     [(L, "I barely know him. We've only met once or twice.")],
     [(F, "Hardly looks like hard, but it means almost not. Hardly ever, hardly anyone, hardly any time.")]),
  ch(20, [(L, "Say it more formally."), (F, "For an official message: We want to tell you the prices went up. How do we sound professional?")],
     (F, "Your turn. Say the formal version."),
     [(L, "We'd like to inform you that our prices have increased.")],
     [(F, "We'd like to inform you is softer and more formal than we want to tell you. And increased sounds more professional than went up.")]),
 ], [
  (F, "And those are all twenty questions! You climbed the whole mountain."),
  (L, "Now, count your final score."),
 ]),
 ("score", "What Your Score Means 📊", "t_score", [
  (F, "Here's a simple guide. Remember, this is a quick check, not an official result."),
  (L, "Zero to six points. You're building your base at A1 or A2. That's a great place to start, and everything gets easier from here."),
  (F, "Seven to eleven points. You're around B1. You can handle daily life. Now push your listening with longer conversations."),
  (L, "Twelve to fifteen points. You're around B2. Focus on phrasal verbs, tone, and speaking about opinions."),
  (F, "Sixteen to twenty points. You're touching C1. Work on idioms, formal English and natural rhythm."),
  (L, "Whatever your number, write it in the comments. We'd love to see where everyone is."),
  (F, "And tell us which question surprised you the most."),
  (L, "Here's our challenge for you. Play this episode one more time next weekend and see if your score goes up."),
  (F, "If you want a fuller picture, take the level test on our website, english dot fast furious markets dot com."),
  (L, "After the test, you can practice the exact sounds you need with IPA sounds and real audio."),
  (F, "Shadow the passages for your level, and let smart review bring back the words you forget."),
  (L, "Want a daily plan? Join the thirty day challenge. Just a few minutes a day."),
  (F, "And every morning on this channel, we post a new Short with five words to say right."),
  (L, "Thanks for taking the level test with FuryVocab. Subscribe for a new lesson every day."),
  (F, "See you next weekend. Keep climbing!"),
  (L, "Bye!"),
 ]),
]
VOCAB = [
 ("nice to meet you too", "t_a1", "/naɪs tə miːt juː tuː/", "a polite reply when you meet someone"),
 ("years old", "t_a1", "/jɪrz oʊld/", "how we say age in English"),
 ("grab lunch", "t_a2", "/ɡræb lʌntʃ/", "have a quick lunch together"),
 ("sounds good", "t_a2", "/saʊndz ɡʊd/", "yes, I like the plan"),
 ("a quarter past", "t_a2", "/ə ˈkwɔːrtɚ pæst/", "fifteen minutes after the hour"),
 ("i'd rather", "t_b1", "/aɪd ˈræðɚ/", "I prefer to"),
 ("worn out", "t_b1", "/wɔːrn aʊt/", "very, very tired"),
 ("well done", "t_b1", "/wel dʌn/", "great job"),
 ("called off", "t_b2", "/kɔːld ɔːf/", "cancelled"),
 ("where you're coming from", "t_b2", "/wer jʊr ˈkʌmɪŋ frʌm/", "I understand your reasons"),
 ("despite", "t_b2", "/dɪˈspaɪt/", "even with something, used without of"),
 ("beat around the bush", "t_c1", "/biːt əˈraʊnd ðə bʊʃ/", "avoid saying the main point"),
 ("we'd like to inform you", "t_c1", "/wiːd laɪk tə ɪnˈfɔːrm juː/", "a formal way to tell news"),
]
