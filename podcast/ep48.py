# FuryVocab Podcast Episode 48: Talk About Nature and the Outdoors in English
from pk import part
SCENES = {
 "p48_hello": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🌲", 460, 80, 130), ("⛰️", 690, 90, 110), ("🐿️", 640, 240, 90)], "wave", "OUTSIDE"),
 "p48_forest": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🌳", 460, 80, 130), ("🍄", 690, 100, 110), ("🦉", 640, 240, 90)], "think", "FOREST"),
 "p48_water": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🏞️", 460, 80, 130), ("🐟", 690, 100, 110), ("🛶", 640, 240, 90)], "point", "WATER"),
 "p48_hike": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🥾", 460, 80, 130), ("🎒", 690, 100, 110), ("🧭", 640, 240, 90)], "speak", "A HIKE"),
 "p48_care": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("♻️", 460, 80, 130), ("🌱", 690, 100, 110), ("💚", 640, 240, 90)], "yay", "TAKE CARE"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p48_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I love nature, from a safe distance.
F How safe?
L A window.
F Today we go outside and talk about nature in English.
L Forests, water, hiking, and caring for the planet.
F You'll learn words to describe a place you love.
L When you hear your turn, pause and speak.
F Boots on. Let's walk.
"""),
 part("forest", "Part 1 · In the Forest 🌳", "p48_forest", """
F A forest is a large area full of trees.
L People also say woods, especially for a smaller one.
F Let's go for a walk in the woods.
L A path is a narrow way for walking.
F Follow the path, and don't step on the plants.
L The leaves turn yellow and red in autumn.
F Turn here means change color.
L It's so peaceful here.
F Peaceful means calm and quiet.
L You can hear the birds singing.
F And you can smell the fresh air after rain.
L I saw a squirrel carrying something huge.
F That was your sandwich.
L Your turn. Describe a forest with one adjective. The forest is. |p
F Lovely. I can almost hear it.
"""),
 part("water", "Part 2 · By the Water 🏞️", "p48_water", """
F Now let's find some water.
L A river moves. A lake stays still and has land all around.
F A stream is a very small river.
L A waterfall is water dropping from a high place.
F The view is breathtaking.
L Breathtaking means so beautiful that you stop for a moment.
F You can sit on the bank of the river.
L Here, bank means the land beside the water, not the money place.
F Some people go fishing. Others go for a swim.
L Is it safe to swim here?
F Always ask that before you jump in.
L The water looks clear. You can see the stones at the bottom.
F Your turn. Ask if it's safe to swim. Is it. |p
L Smart. Ask first, splash later.
"""),
 part("hike", "Part 3 · Going for a Hike 🥾", "p48_hike", """
F A hike is a long walk in nature, often up and down hills.
L How long is the trail?
F A trail is a marked path for walking.
L Is it steep?
F Steep means it goes up very sharply.
L It's an easy walk, mostly flat.
F Bring water, a snack and a rain jacket.
L And good shoes. Not slippers.
F You learned that the hard way.
L Let's take a break.
F Take a break means stop and rest for a little while.
L Are we there yet?
F Almost. It's just over the hill.
L The top of a mountain is called the peak.
F When you reach it, you say, we made it.
L Your turn. Ask how long the trail is. How long. |p
F Great. Now you can plan your day.
"""),
 part("care", "Part 4 · Taking Care of Nature ♻️", "p48_care", """
F We love these places, so we look after them.
L Look after means take care of.
F Please take your rubbish with you.
L Rubbish is British. Americans say trash or garbage.
F Don't feed the animals.
L Even if they look at you with big eyes.
F We should recycle bottles and cans.
L Recycle means use materials again.
F Planting a tree is a small thing that lasts for years.
L Wildlife means wild animals and plants.
F Keep a distance from wildlife.
L A window distance is perfect.
F Your turn. Say one thing you do for nature. I try to. |p
L Well done. The trees say thank you.
"""),
 part("fix", "Quick Fixes 🔧", "p48_water", """
F Let's fix some outdoor mistakes.
L Number one. I like the nature.
F Say, I like nature, without the.
L Number two. We went to hiking.
F Say, we went hiking.
L Go plus the ing form for activities. Go swimming, go fishing.
F Number three. The sceneries are beautiful.
L Say, the scenery is beautiful. It has no plural.
F Your turn. Say you went hiking. Last weekend, we. |p
L Perfect, and no extra to.
"""),
 part("recap", "Review and Quiz 📝", "p48_hello", """
F Quiz time. Answer before Leo does.
F What's a very small river? |p
L A stream.
F What means calm and quiet? |p
L Peaceful.
F What's the top of a mountain? |p
L The peak.
F What means take care of? |p
L Look after.
F What means going up very sharply? |p
L Steep.
F Fantastic. Your challenge is to describe your favorite outdoor place in three sentences.
L More listening practice is at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm opening the window.
"""),
]
VOCAB = [
 ("path", "p48_forest", "/pæθ/", "a way for walking"),
 ("peaceful", "p48_forest", "/ˈpiːsfəl/", "calm and quiet"),
 ("stream", "p48_water", "/striːm/", "a small river"),
 ("waterfall", "p48_water", "/ˈwɔːtərfɔːl/", "falling water"),
 ("trail", "p48_hike", "/treɪl/", "a marked path"),
 ("steep", "p48_hike", "/stiːp/", "going up sharply"),
 ("peak", "p48_hike", "/piːk/", "the top"),
 ("look after", "p48_care", "/lʊk ˈæftər/", "take care of"),
 ("wildlife", "p48_care", "/ˈwaɪldlaɪf/", "wild animals and plants"),
]
