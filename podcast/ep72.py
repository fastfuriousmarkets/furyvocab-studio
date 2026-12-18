# FuryVocab Weekend Special: Shadow With Me 6, three stories to repeat out loud (a big interview, the wrong train, grandma's recipe)
from pk import part
SCENES = {
 "s72_intro": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎧", 450, 70, 140), ("🗣️", 690, 80, 120), ("📖", 640, 250, 80)], "wave", "SHADOW WITH ME 6"),
 "s72_job": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("💼", 460, 80, 130), ("🤝", 690, 100, 110), ("⏰", 640, 250, 80)], "speak", "STORY 1"),
 "s72_train": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🚆", 460, 80, 130), ("🗺️", 690, 100, 110), ("😅", 640, 250, 80)], "think", "STORY 2"),
 "s72_recipe": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("📒", 460, 80, 130), ("🍲", 690, 100, 110), ("👵", 640, 250, 80)], "yay", "STORY 3"),
}
PARTS = [
 part("intro", "Welcome to Shadow With Me 6 🎧", "s72_intro", """
F Welcome to a weekend special on FuryVocab. It's Shadow With Me, number six.
L Shadowing means you repeat right after the speaker.
F Copy the sounds, the stress and the feeling.
L Today we have three short stories. A job interview, a wrong train and a family recipe.
F First, listen to the story. Then repeat it line by line.
L Last, answer three questions out loud.
F Don't read. Just listen and copy.
L Like a parrot. A smart parrot.
F Headphones on. Story one.
"""),
 part("job", "Story 1 · The Big Interview 💼", "s72_job", """
L Listen first.
L On Monday, I had a job interview at nine.
L I woke up early and ironed my best shirt.
L On the way, I spilled coffee on my sleeve.
L I wanted to go home, but there was no time.
L In the interview, I smiled and said, sorry, it's been an exciting morning.
L The manager laughed, and the interview felt easy after that.
L On Friday, they called. I got the job.
F Spilled means dropped a drink by accident. It's been an exciting morning is a funny, polite way to explain.
F Now repeat after me.
L On Monday, I had a job interview at nine. |p
L I woke up early and ironed my best shirt. |p
L On the way, I spilled coffee on my sleeve. |p
L I wanted to go home, but there was no time. |p
L I smiled and said, sorry, it's been an exciting morning. |p
L The manager laughed. |p
L On Friday, they called. I got the job. |p
F Three questions. What time was the interview? |p
L At nine.
F What went wrong on the way? |p
L Coffee on the sleeve.
F What would you say in that situation? |p
L Great answer.
"""),
 part("train", "Story 2 · The Wrong Train 🚆", "s72_train", """
F Listen first.
F Last summer, I visited a new city with my brother.
F We were tired, so we jumped on the first train we saw.
F After twenty minutes, the view looked strange.
F There were cows instead of buildings.
F I asked a woman, excuse me, does this train go to the city center?
F She smiled and said, no, it goes the other way.
F We got off at the next stop and found a tiny cafe.
F It was the best mistake of our trip.
L Jumped on means got on very quickly. The other way means the opposite direction.
L Now repeat after Fury.
F Last summer, I visited a new city with my brother. |p
F We jumped on the first train we saw. |p
F After twenty minutes, the view looked strange. |p
F There were cows instead of buildings. |p
F Excuse me, does this train go to the city center? |p
F No, it goes the other way. |p
F It was the best mistake of our trip. |p
L Three questions. Who was Fury with? |p
F Her brother.
L What did they see instead of buildings? |p
F Cows.
L Tell me about a travel mistake you made. |p
F Wonderful.
"""),
 part("recipe", "Story 3 · Grandma's Recipe 🍲", "s72_recipe", """
L Listen first.
L My grandma never wrote her recipes down.
L She cooked with her hands and her heart.
L One day, I asked her to teach me her famous soup.
L She said, a little of this, a pinch of that.
L I wrote everything in a small notebook.
L My first try was too salty, and my second was too plain.
L On the third try, it tasted just like hers.
L Now the notebook is my favourite book.
F A pinch is a very small amount, like salt between two fingers. Just like hers means exactly the same.
F Now repeat after me.
L My grandma never wrote her recipes down. |p
L She cooked with her hands and her heart. |p
L I asked her to teach me her famous soup. |p
L She said, a little of this, a pinch of that. |p
L My first try was too salty. |p
L On the third try, it tasted just like hers. |p
L Now the notebook is my favourite book. |p
F Three questions. What did grandma never do? |p
L Write her recipes down.
F What was wrong with the first try? |p
L Too salty.
F What dish from your family would you like to learn? |p
L Delicious answer.
"""),
 part("words", "Words to Keep 📝", "s72_intro", """
F Let's keep the best words. Repeat each one.
L Ironed. |p
F Spilled. |p
L Jumped on. |p
F Instead of. |p
L The other way. |p
F A pinch. |p
L Just like. |p
F Now pick one story and retell it in your own words. You have a moment. |p
L Take another moment if you like. |p
F Retelling is where the words become yours.
"""),
 part("bye", "See You Next Time 👋", "s72_intro", """
F Great shadowing today.
L Tell us which story you liked in the comments.
F Come back tomorrow and repeat your favorite one without reading.
L You can practice more shadowing at english dot fast furious markets dot com.
F Thanks for listening.
L Bye! I'm going to check which way my train goes.
"""),
]
VOCAB = [
 ("ironed", "s72_job", "/ˈaɪərnd/", "made clothes flat"),
 ("spilled", "s72_job", "/spɪld/", "dropped a drink"),
 ("jumped on", "s72_train", "/dʒʌmpt ɑːn/", "got on quickly"),
 ("instead of", "s72_train", "/ɪnˈsted əv/", "in place of"),
 ("the other way", "s72_train", "/ði ˈʌðər weɪ/", "the opposite direction"),
 ("a pinch", "s72_recipe", "/ə pɪntʃ/", "a tiny amount"),
 ("just like", "s72_recipe", "/dʒʌst laɪk/", "exactly the same"),
]
