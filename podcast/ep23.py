# FuryVocab Weekend Special: Shadow With Me 2, three winter stories at three levels
F, L = "Fury", "Leo"
SNOW = ("#E8F4FF", "#F7FBFF", "#D9E6F2")
SCENES = {
 "w23_intro": (SNOW, [("❄️", 450, 60, 130), ("🎧", 690, 100, 110), ("🗣️", 640, 250, 80)], "listen", "SHADOW WITH ME 2"),
 "w23_snow": (SNOW, [("🌨️", 460, 50, 130), ("🚌", 690, 120, 110), ("🧤", 620, 250, 80)], "wave", "STORY 1"),
 "w23_market": (("#FFF0E0", "#FFF9F2", "#D9C2A5"), [("🏮", 450, 60, 120), ("🥨", 690, 110, 110), ("☕", 620, 250, 80)], "yay", "STORY 2"),
 "w23_call": ("ROOM", [("📱", 460, 90, 130), ("🌍", 690, 90, 110), ("🫖", 630, 250, 80)], "speak", "STORY 3"),
 "w23_end": (SNOW, [("🏆", 470, 60, 140), ("⛄", 690, 90, 110), ("⭐", 640, 250, 80)], "yay", "GREAT JOB"),
}
S1 = ["When I opened the curtains this morning, everything was white.",
      "Snowflakes were falling slowly, and the street was completely quiet.",
      "I got bundled up in my thickest coat, a scarf, and my warm mittens.",
      "The sidewalk was so slippery that I walked like a penguin.",
      "At the bus stop, everyone was stamping their feet to stay warm.",
      "The bus was ten minutes late, but nobody complained.",
      "A little boy next to me was trying to catch snowflakes with his hands.",
      "When the bus finally came, the windows were all foggy inside.",
      "I was a bit late for work, but I smiled the whole way there."]
S2 = ["On Saturday evening, I met two friends at the winter market downtown.",
      "The whole square was glowing with thousands of tiny lights.",
      "We walked slowly from stall to stall, looking at handmade gifts.",
      "The air smelled like cinnamon, roasted nuts, and fresh bread.",
      "My friend bought a cup of hot cocoa that was still steaming.",
      "It was freezing cold, so we kept our hands around our cups.",
      "We found a tiny stall selling candles shaped like little houses.",
      "I couldn't resist, so I bought one for my mom.",
      "We stayed until the lights went off, laughing the whole time."]
S3 = ["My parents live on the other side of the world, so I call them every Sunday.",
      "Because of the time difference, it's morning for them and evening for me.",
      "I made a pot of tea and sat by the window with a blanket.",
      "When my mom answered, the first thing she said was, you look tired.",
      "I told her about the snow, the market, and my busy week at work.",
      "My dad held his phone up so I could see the sunny garden behind him.",
      "It felt strange to see summer flowers while snow was falling outside my window.",
      "Before we hung up, they said they miss me, and I said I miss them too.",
      "The call was short, but it made my whole week feel warmer."]

def story(key, title, intro, sents, tip):
    out = [(F, intro), (L, "Level one. Just listen to the whole story first. Don't repeat yet. Try to picture it.")]
    out += [(F if i % 2 == 0 else L, s) for i, s in enumerate(sents)]
    out.append((F, "Level two. Now repeat each sentence right after us. Copy our speed, our stress and our feeling."))
    out += [(F if i % 2 == 0 else L, s, "pause") for i, s in enumerate(sents)]
    out.append((L, "Level three, the challenge. We say only the beginning of each sentence. You finish it from memory."))
    for i, s in enumerate(sents[:7]):
        words = s.split(); half = " ".join(words[:max(3, len(words) // 2)])
        out.append((F if i % 2 == 0 else L, half + "...", "pause"))
        out.append((L if i % 2 == 0 else F, s))
    out.append((F, tip))
    return (key, title, key, out)

PARTS = [
 ("intro", "Shadow With Me: Winter Stories ❄️", "w23_intro", [
  (F, "Hi everyone, welcome to a weekend special on FuryVocab. I'm Fury."),
  (L, "And I'm Leo. And today, we're back with one of your favorite episodes. Shadow With Me."),
  (F, "So many of you asked for another one, so this time we made it a winter edition, with three brand new stories."),
  (L, "If you're new, shadowing means you listen to a speaker and repeat right after them, almost at the same time, like their shadow."),
  (F, "It's one of the best ways to improve your pronunciation, your rhythm, and your fluency, all at once."),
  (L, "Because you're not just learning words. You're copying the music of English. Where we pause, which words we stress, how words connect."),
  (F, "Today's three stories are a snowy morning on the way to work, an evening at a winter market with friends, and a video call with family who live far away."),
  (L, "And even if it's summer where you live right now, that's okay. Winter words are useful everywhere, especially when you travel."),
  (F, "Each story has three levels. Level one, you listen. Level two, you repeat every sentence. Level three, we start the sentence, and you finish it from memory."),
  (L, "A few tips before we start. First, speak out loud if you can. Your mouth needs the practice, not just your ears."),
  (F, "Second, don't worry about being perfect. If you miss a word, just keep going with us. Shadowing is about flow."),
  (L, "And third, try to copy the feeling too. If the story is happy, sound happy. If it's cozy, sound relaxed."),
  (F, "Ready? Let's warm up your voice with one sentence. Repeat after me. It's cold outside, but I'm ready to speak.", "pause"),
  (L, "One more time, with a smile. It's cold outside, but I'm ready to speak.", "pause"),
  (F, "Perfect. Let's start with story one."),
 ]),
 story("w23_snow", "Story 1 · A Snowy Morning 🌨️", "Story one. A snowy morning on the way to work. This one uses the past tense.", S1,
       "Nice work. Notice how we connected words. Bundled up sounds like bundled dup, and walked like sounds like walk tlike. That linking makes you sound smooth."),
 ("w23_talk1", "Between the Stories ☕", "w23_snow", [
  (L, "Fury, I love the word bundled up. It's so visual."),
  (F, "Right? Bundled up means wearing lots of warm layers, so you look like a big soft bundle."),
  (L, "And slippery is a great one for winter travel. Slippery means smooth and wet, so it's easy to fall."),
  (F, "You'll often see signs that say, careful, slippery when wet. Now let's move to a warmer place, the winter market."),
 ]),
 story("w23_market", "Story 2 · The Winter Market 🏮", "Story two. An evening at the winter market. Listen for the describing words.", S2,
       "Great job. This story is full of senses. Glowing for light, steaming for hot drinks, and smelled like for smells. Using your senses makes any story come alive."),
 ("w23_talk2", "Between the Stories 🕯️", "w23_market", [
  (F, "Leo, have you ever been to a winter market?"),
  (L, "Yes, once, and I spent way too much money on snacks. Every stall had something delicious."),
  (F, "A stall is a small table or booth where people sell things, often outside. Markets have lots of stalls."),
  (L, "And I couldn't resist is such a useful phrase. It means I wanted it so much that I had to buy it or do it."),
  (F, "Your turn. Say one thing you couldn't resist recently. I couldn't resist.", "pause"),
  (L, "I couldn't resist a second slice of cake last night. Okay, now our final story, and it's a warm one."),
 ]),
 story("w23_call", "Story 3 · A Call Across the World 📱", "Story three. A video call with family far away. The longest sentences are in this one, so take your time.", S3,
       "Wonderful. These sentences were longer, so if level three was hard, that's completely normal. Try this story again tomorrow, and you'll feel the difference."),
 ("end", "Great Job! 🏆", "w23_end", [
  (F, "You did it! Three winter stories, three levels each. That's a serious speaking workout."),
  (L, "Let's review today's words and phrases. Snowflakes, bundled up, mittens, slippery, foggy."),
  (F, "Glowing, stall, steaming, hot cocoa, freezing cold, and I couldn't resist."),
  (L, "Time difference, and miss you."),
  (F, "Quiz time. Question one. The street is wet and icy, and it's easy to fall. What word describes it?"),
  (L, "Question two. You see a candle you love and you buy it, even though you didn't plan to. What can you say?"),
  (F, "Write your answers in the comments, and tell us which story was the easiest and which was the hardest for you."),
  (L, "Here's our tip. Do this episode three times this week. The first time is hard, the second time is better, and the third time feels natural."),
  (F, "And record yourself during level two once. Listen back and compare it with us."),
  (L, "If you want more shadowing, our website has shadowing passages on work, weather, food, family, travel and more."),
  (F, "Visit english dot fast furious markets dot com. You can also practice every English sound with IPA and real audio, and review today's phrases with smart review."),
  (L, "And if you started our thirty day challenge yesterday, today counts as your day two. Great job."),
  (F, "Remember, there's a new Short on the channel every morning and every evening."),
  (L, "Thanks for shadowing with FuryVocab. Stay warm, and keep speaking!"),
  (F, "Bye!"),
 ]),
]
VOCAB = [
 ("snowflakes", "w23_snow", "/ˈsnoʊfleɪks/", "small pieces of falling snow"),
 ("bundled up", "w23_snow", "/ˈbʌndəld ʌp/", "wearing lots of warm layers"),
 ("mittens", "w23_snow", "/ˈmɪtənz/", "warm gloves without separate fingers"),
 ("slippery", "w23_snow", "/ˈslɪpəri/", "smooth or icy, easy to fall"),
 ("foggy", "w23_snow", "/ˈfɑːɡi/", "covered with mist, hard to see through"),
 ("glowing", "w23_market", "/ˈɡloʊɪŋ/", "shining with soft warm light"),
 ("stall", "w23_market", "/stɔːl/", "a small booth where people sell things"),
 ("steaming", "w23_market", "/ˈstiːmɪŋ/", "so hot that you can see steam"),
 ("hot cocoa", "w23_market", "/hɑːt ˈkoʊkoʊ/", "a hot chocolate drink"),
 ("freezing cold", "w23_market", "/ˈfriːzɪŋ koʊld/", "extremely cold"),
 ("couldn't resist", "w23_market", "/ˈkʊdənt rɪˈzɪst/", "wanted it too much to say no"),
 ("time difference", "w23_call", "/taɪm ˈdɪfrəns/", "the gap in clock time between two places"),
 ("miss you", "w23_call", "/mɪs juː/", "I feel sad because you are far away"),
]
