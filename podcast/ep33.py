# FuryVocab Podcast Episode 33: Talk About the Weather and Seasons in English
from pk import part
SCENES = {
 "p33_hello": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🌤️", 460, 80, 130), ("☔", 700, 70, 110), ("🌈", 650, 230, 90)], "wave", "WEATHER TALK"),
 "p33_open": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("☀️", 460, 80, 130), ("💬", 690, 100, 110), ("🙂", 640, 240, 90)], "speak", None),
 "p33_rain": (("#DDE7F2", "#F2F6FB", "#BFC8D6"), [("🌧️", 460, 80, 130), ("☂️", 690, 100, 110), ("⛈️", 640, 240, 90)], "oops", "RAINY DAYS"),
 "p33_temp": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🌡️", 460, 80, 130), ("🥵", 690, 100, 110), ("🥶", 640, 240, 90)], "warn", None),
 "p33_season": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🌸", 460, 80, 130), ("🍂", 690, 100, 110), ("❄️", 640, 240, 90)], "yay", "FOUR SEASONS"),
 "p33_plan": ("ROOM", [("📱", 460, 80, 130), ("🧺", 690, 100, 110), ("🧥", 640, 240, 90)], "think", None),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p33_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. Today's topic is the one thing everyone on Earth can complain about together.
F The weather.
L I used to know two sentences. It is hot. It is cold.
F Those are fine, but the conversation ends right there.
L It did. People looked at me, and then they looked at the sky.
F Today we'll learn how to start a chat about the weather, describe rain and temperature, talk about seasons and make plans.
L Weather is the easiest small talk in English, so it's worth ten minutes.
F When you hear your turn, pause and answer out loud.
L Let's look out of the window.
"""),
 part("open", "Part 1 · Opening a Chat ☀️", "p33_open", """
F A weather comment is usually an invitation to talk, not a science report.
L So when someone says, lovely day, isn't it?
F You agree and add something. It really is. I might eat lunch outside.
L The little question at the end, isn't it, asks you to agree.
F Here are more openers. Can you believe this wind?
L Looks like it's clearing up. Clearing up means the clouds are going away.
F It's much nicer than yesterday, don't you think?
L And a complaint that makes friends. Not again, more rain.
F The key is to answer with a bit more than yes.
L Yes, and. Yes, and I forgot my umbrella. Yes, and my laundry is outside.
F Perfect. Then you can move to another topic. Any plans for the afternoon?
L The weather opens the door, and then you walk through it.
F Your turn. Someone says, beautiful morning, isn't it? Answer with one extra detail. |p
L Nice. You've just had a real conversation.
"""),
 part("rain", "Part 2 · Rain, Wind and Storms 🌧️", "p33_rain", """
F English has many words for rain.
L Of course it does. Tell me from small to big.
F Drizzle is very light rain, tiny drops.
L The kind where you don't know if you need an umbrella.
F A shower is a short period of rain that stops quickly.
L Then there's pouring. It's pouring means it's raining very hard.
F And bucketing down, which people in Britain love.
L What about the old phrase with cats and dogs?
F Raining cats and dogs is well known, but many native speakers say pouring much more often.
L Good to know. I'll stop looking for falling puppies.
F For wind, a breeze is gentle. A gust is a sudden strong push of wind.
L And for storms, thunder is the sound, lightning is the flash.
F If you get very wet, you're soaked.
L I got soaked on the way here. Easy.
F Your turn. Describe the worst rain you remember. It was. |p
L I hope you had dry socks afterwards.
"""),
 part("temp", "Part 3 · Hot, Cold and Everything Between 🌡️", "p33_temp", """
F Let's go past hot and cold.
L From coldest, please.
F Freezing is extremely cold. Chilly is a little cold, enough for a jacket.
L Mild means not too cold and not too hot.
F Warm is pleasant. Then boiling, for very hot.
L And humid, when the air feels wet and your shirt sticks to you.
F Humid is very useful in many countries. It's not the heat, it's the humidity.
L People say that sentence with great seriousness.
F They really do. You can also say muggy, which is warm, wet and uncomfortable.
L How do I talk about numbers?
F It's thirty degrees. In some places that's Celsius, in the United States it's Fahrenheit.
L So thirty can mean beach day or frozen nose.
F Exactly, so check. You can also say, it feels like thirty five.
L I'm freezing and I'm boiling describe how you feel, not only the sky.
F Your turn. What's the weather like where you are? It's. And it feels. |p
L Thank you for the report. Very professional.
"""),
 part("season", "Part 4 · Seasons and Favorites 🌸", "p33_season", """
F Many places have four seasons. Spring, summer, autumn and winter.
L Americans often say fall instead of autumn.
F Some places have two main seasons, a rainy season and a dry season.
L Both are perfect topics. Visitors love to hear about them.
F To say your favorite, try, I'm a summer person.
L That means you love summer. I'm a winter person, because I love blankets.
F Add what you see. In spring, the flowers come out.
L In autumn, the leaves change color.
F In winter, the days get shorter. In summer, they stretch out.
L And what do you do? I go swimming. I stay in and read.
F Stay in means stay at home instead of going out.
L One more, I can't stand the heat. That means you dislike it a lot.
F Your turn. Which season person are you, and why? I'm a. |p
L If you said blanket season, you're my friend.
"""),
 part("plan", "Part 5 · Plans That Depend on the Sky 📱", "p33_plan", """
F Finally, weather changes our plans.
L So we need if.
F If it stays dry, we'll have a picnic. If it rains, we'll watch a film.
L Notice, after if we use the present, not will.
F Right. If it rains, not if it will rain.
L How about the forecast?
F The forecast says it might snow. A forecast is the prediction.
L Might means it's possible but not certain.
F You can also say, there's a chance of showers.
L And when plans fail, it got rained off, or, it was called off because of the storm.
F Called off means cancelled.
L Last tip, bring a jacket, just in case.
F Just in case means to be ready for something that may happen.
L Your turn. Make one weekend plan with if. If it's sunny, I'll. |p
F Great grammar, and a nice plan too.
"""),
 part("practice", "Practice · At the Bus Stop ☂️", "p33_plan", """
F Listen to a real kind of chat. Two strangers are waiting at a bus stop.
L Chilly this morning, isn't it?
F It really is. I should have worn a warmer coat.
L The forecast said it would be mild today.
F Well, the forecast was feeling optimistic.
L Looks like it might rain later too.
F Oh no. I left my umbrella at home.
L If it starts pouring, you can share mine.
F That's very kind of you. Do you prefer this time of year?
L Not really. I'm a summer person. I love long evenings.
F I'm the opposite. I like staying in with a warm drink when it's cold.
L That does sound nice. Oh, it's clearing up over there.
F Maybe we're lucky after all. Here's the bus. Enjoy your day.
L You too. Stay dry.
F Notice how each answer adds something new, so the chat keeps going.
L Your turn. Chilly this morning, isn't it? Answer with a detail. |p
F The forecast says rain later. What do you say? |p
L Do you prefer hot or cold days? Answer, and ask me back. |p
F Say a friendly goodbye as your bus arrives. |p
L Very natural. I'd wait at a bus stop with you any day.
"""),
 part("recap", "Review & Quiz 📝", "p33_hello", """
F Quiz time. Answer before Leo does.
F What's very light rain with tiny drops? |p
L Drizzle.
F A word for a little cold, enough for a jacket? |p
L Chilly.
F When the air feels wet and heavy, it is what? |p
L Humid.
F If you're completely wet, you're what? |p
L Soaked.
F And a phrase that means cancelled? |p
L Called off.
F Wonderful. Today's challenge, start one weather chat with a real person.
L Then add yes, and something more. Listen and shadow more at english dot fast furious markets dot com.
F Thanks for joining us. Stay dry.
L Or enjoy getting soaked. Bye!
"""),
]
VOCAB = [
 ("clearing up", "p33_open", "/ˈklɪrɪŋ ʌp/", "the clouds are going away"),
 ("drizzle", "p33_rain", "/ˈdrɪzəl/", "very light rain"),
 ("pouring", "p33_rain", "/ˈpɔːrɪŋ/", "raining very hard"),
 ("breeze", "p33_rain", "/briːz/", "a gentle wind"),
 ("soaked", "p33_rain", "/soʊkt/", "completely wet"),
 ("chilly", "p33_temp", "/ˈtʃɪli/", "a little cold"),
 ("mild", "p33_temp", "/maɪld/", "not too hot or cold"),
 ("humid", "p33_temp", "/ˈhjuːmɪd/", "warm air that feels wet"),
 ("summer person", "p33_season", "/ˈsʌmɚ ˈpɝːsən/", "someone who loves summer"),
 ("stay in", "p33_season", "/steɪ ɪn/", "stay at home"),
 ("forecast", "p33_plan", "/ˈfɔːrkæst/", "a weather prediction"),
 ("called off", "p33_plan", "/kɔːld ɔːf/", "cancelled"),
 ("just in case", "p33_plan", "/dʒʌst ɪn keɪs/", "to be ready if it happens"),
]
