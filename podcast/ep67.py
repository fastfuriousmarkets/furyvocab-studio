# FuryVocab Podcast Episode 67: Describe Your Neighborhood in English (places, what is near, good and bad points, neighbors, changes)
from pk import part
SCENES = {
 "p67_hello": (("#E6FFF4", "#F6FFFB", "#CFE7DC"), [("🏘️", 460, 80, 130), ("🌳", 690, 90, 110), ("🙂", 640, 240, 90)], "wave", "MY NEIGHBORHOOD"),
 "p67_places": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🏪", 460, 80, 130), ("☕", 690, 100, 110), ("🏫", 640, 240, 90)], "point", "PLACES NEAR ME"),
 "p67_where": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("📍", 460, 80, 130), ("🚶", 690, 100, 110), ("🗺️", 640, 240, 90)], "think", "HOW FAR IS IT"),
 "p67_good": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("👍", 460, 80, 130), ("👎", 690, 100, 110), ("⚖️", 640, 240, 90)], "speak", "GOOD AND BAD POINTS"),
 "p67_people": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("👋", 460, 80, 130), ("🐕", 690, 100, 110), ("🏠", 640, 240, 90)], "yay", "THE PEOPLE"),
 "p67_change": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🏗️", 460, 80, 130), ("🕰️", 690, 100, 110), ("✨", 640, 240, 90)], "think", "HOW IT CHANGED"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p67_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. Today I want to talk about my street. It has a famous cat.
F Today we learn to describe your neighborhood in English.
L Neighborhood means the area around your home, right?
F Yes. The streets, the shops, the people near you.
L People ask about it all the time. Where do you live? What's it like?
F And most learners only say, it's okay.
L Guilty.
F Today we'll talk about places, distance, good and bad points, the people and how it changed.
L When I hear my turn, I pause and speak.
F Exactly. Let's take a walk around the block.
"""),
 part("places", "Part 1 · Places Near Me 🏪", "p67_places", """
F Let's start with places. Use there is and there are.
L There's a small supermarket on my street.
F There's is short for there is.
L There are two cafes and a bakery near my flat.
F Good. Now add a little detail.
L There's a park at the end of the road. It's great for running.
F At the end of the road is a useful phrase.
L We also have a market every Sunday morning.
F Nice. What's missing in your area?
L There isn't a cinema. I have to take the bus to see a film.
F There isn't, or there aren't any, for things you don't have.
L There aren't any big shops, but that's fine.
F You can also say, my neighborhood has a lot of trees.
L Has a lot of. Easy.
F Your turn. Name three places in your neighborhood. There's a. |p
L Great. I can see your street already.
"""),
 part("where", "Part 2 · How Far Is It? 📍", "p67_where", """
F People also want to know distance.
L How far is the station from your home?
F Answer with time. It's a five minute walk.
L A five minute walk. No s on minute.
F Good catch. It's ten minutes by bus.
L It's about two kilometers away.
F About makes it less exact. That's natural.
L My office is just around the corner.
F Just around the corner means very close.
L The bakery is right next to my building.
F Right makes it even closer.
L And the beach? It's a bit far. Maybe forty minutes by car.
F A bit far is honest and polite.
L Everything I need is within walking distance.
F Within walking distance means you can walk there.
L Your turn. How far is your nearest shop? It's a. |p
F Clear. Now we know the map.
"""),
 part("good", "Part 3 · Good and Bad Points 👍", "p67_good", """
F Every area has good and bad points.
L The best thing about my neighborhood is the food.
F The best thing about is a great sentence starter.
L It's quiet at night, so I sleep well.
F Quiet, safe, clean, friendly. All good words.
L It's very convenient. The bus stops right outside.
F Convenient means easy and useful.
L The worst thing is the traffic in the morning.
F The worst thing is balances the picture.
L It's a bit noisy on weekends.
F A bit softens a complaint.
L Parking is a nightmare.
F A nightmare means very difficult. Very natural.
L On the one hand, it's lively. On the other hand, it's crowded.
F On the one hand and on the other hand show both sides.
L Your turn. Say one good thing and one bad thing. The best thing about my neighborhood is. |p
F Balanced and honest. Very good.
"""),
 part("people", "Part 4 · The People 👋", "p67_people", """
F Now the people who live near you.
L My neighbors are really friendly.
F Neighbors are the people who live next to you.
L We say hello in the morning, but we don't talk much.
F That's very normal in cities.
L My neighbor upstairs plays the piano.
F Upstairs, downstairs, next door. Good place words.
L The woman next door has three dogs.
F It's a family area, so there are lots of kids.
L A lot of students live here because the university is close.
F You can also say, it's a mix of young and old people.
L A mix of. Nice.
F Do you know your neighbors well?
L I know them by face, but not by name.
F By face, not by name. That's a lovely phrase.
L Your turn. Describe your neighbors. My neighbors are. |p
F Warm and clear. I'd like to visit.
"""),
 part("change", "Part 5 · How It Changed 🏗️", "p67_change", """
F Places change. Let's talk about the past and now.
L Ten years ago, there were only fields here.
F There were for the past. Good.
L Now there are tall buildings everywhere.
F They built a new shopping center last year.
L They built is fine when you don't know who.
F It used to be very quiet, but now it's busy.
L Used to shows the old situation.
F It has become more expensive.
L Has become shows a change up to now.
F They're building a new metro line.
L Are building, it's happening now.
F I hope they keep the old park.
L I hope so too. The famous cat lives there.
F Your turn. Say how your area changed. It used to be. |p
L Great. Past, present and a little hope.
"""),
 part("practice", "Practice · Tell Me About Your Area 🎧", "p67_hello", """
F Now a full answer. Leo asks. I answer.
L So, Fury, what's your neighborhood like?
F I live in a quiet area near the river. There's a small park and a great bakery.
F The station is a ten minute walk, so it's very convenient.
F The best thing is the trees. The worst thing is the parking.
F My neighbors are friendly. We say hello every morning.
F It used to be very quiet, but now there are more cafes.
L Sounds lovely. Your turn. Where do you live? Answer in one sentence. I live in. |p
F Now say what's near you. There's a. |p
F Now one good and one bad point. |p
L Excellent. That's a real answer, not just okay.
"""),
 part("recap", "Wrap Up and Quiz 📝", "p67_hello", """
F Let's review. What does neighborhood mean? |p
L The area around your home.
F How do you say very close? |p
L Just around the corner.
F What does within walking distance mean? |p
L You can walk there.
F What does convenient mean? |p
L Easy and useful.
F How do you show both sides? |p
L On the one hand, on the other hand.
F How do you talk about the old situation? |p
L It used to be.
F Wonderful. Your challenge is to describe your street to a friend today.
L More speaking practice is at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to say hello to the famous cat.
"""),
]
VOCAB = [
 ("neighborhood", "p67_hello", "/ˈneɪbərhʊd/", "the area around your home"),
 ("a five minute walk", "p67_where", "/ə faɪv ˈmɪnɪt wɔːk/", "five minutes on foot"),
 ("around the corner", "p67_where", "/əˈraʊnd ðə ˈkɔːrnər/", "very close"),
 ("within walking distance", "p67_where", "/wɪˈðɪn ˈwɔːkɪŋ ˈdɪstəns/", "you can walk there"),
 ("convenient", "p67_good", "/kənˈviːniənt/", "easy and useful"),
 ("a nightmare", "p67_good", "/ə ˈnaɪtmer/", "very difficult"),
 ("next door", "p67_people", "/nekst dɔːr/", "in the home beside you"),
 ("used to be", "p67_change", "/juːst tə biː/", "was in the past"),
]
