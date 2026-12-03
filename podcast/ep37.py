# FuryVocab Weekend Special: Shadow With Me 3, three everyday stories (lost keys, new hobby, a kind stranger)
from pk import part
SCENES = {
 "s37_intro": (("#E6F4FF", "#F6FBFF", "#D6CFC4"), [("🎧", 450, 70, 140), ("🗣️", 690, 80, 120), ("📖", 640, 250, 80)], "wave", "SHADOW WITH ME"),
 "s37_how": ("ROOM", [("👂", 460, 80, 130), ("🔁", 690, 100, 110), ("🗣️", 640, 250, 80)], "point", "HOW TO SHADOW"),
 "s37_keys": ("ROOM", [("🔑", 460, 80, 130), ("🧥", 690, 100, 110), ("😅", 640, 250, 80)], "oops", "STORY 1"),
 "s37_garden": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🌱", 460, 80, 130), ("🍅", 690, 100, 110), ("🪴", 640, 250, 80)], "yay", "STORY 2"),
 "s37_bike": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🌧️", 460, 80, 130), ("🚲", 690, 100, 110), ("🤝", 640, 250, 80)], "speak", "STORY 3"),
 "s37_free": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("🎙️", 460, 80, 130), ("✨", 690, 100, 110), ("💬", 640, 250, 80)], "think", "YOUR VERSION"),
}
KEYS = ["Last night I came home late.", "I reached into my pocket, and my keys weren't there.", "I checked my coat, my bag and even my shoes.",
        "I was starting to panic.", "Then my neighbor opened her window.", "She pointed at the door and laughed.", "The keys were still in the lock.", "They had been there all day."]
GARDEN = ["A few months ago, I decided to grow tomatoes.", "I had no idea what I was doing.", "I bought a small pot and a packet of seeds.", "I watered them every single morning.",
          "For two weeks, nothing happened.", "I almost gave up.", "Then one day, a tiny green leaf appeared.", "I was so proud that I took forty photos."]
BIKE = ["It was pouring, and my bicycle chain came off.", "I tried to fix it, but my hands were slippery.", "People hurried past under their umbrellas.", "Then an older man stopped next to me.",
        "He didn't say much.", "He just knelt down and fixed it in a minute.", "Before I could thank him properly, he waved and walked away.", "I still think about him whenever it rains."]
def story(lines):
    # Slow pass: Fury says it, listener repeats in the pause
    return "\n".join(f"F {t} |p" for t in lines)
def full(who, lines): return "\n".join(f"{who} {t}" for t in lines)
PARTS = [
 part("intro", "Welcome to Shadow With Me 3 🎧", "s37_intro", """
F Hi everyone, welcome to a weekend special on FuryVocab. It's time to shadow again.
L I'm Leo. My voice is warmed up, and so is my tea.
F Today we have three short stories. Lost keys, a first tomato plant and a kind stranger.
L Each story has three rounds. Listen, repeat sentence by sentence, and then shadow.
F By the end you'll have told three stories in past tense, with real rhythm.
L No script to memorize. Just your ears and your mouth.
F Let me explain the method first.
L Then we jump into story one.
"""),
 part("how", "How to Shadow 🔁", "s37_how", """
F Shadowing means speaking along with someone, almost at the same time, like a shadow.
L You copy the sounds, the speed and the music of the sentence.
F Round one, just listen and picture the scene.
L Round two, Fury says one sentence, you repeat it in the pause.
F Round three, the story plays at natural speed, and you speak along, a tiny bit behind.
L If you miss a word, don't stop. Jump back in.
F Stress the important words. In my keys weren't there, the strong words are keys and weren't.
L The small words become quick and quiet.
F That's called rhythm, and it makes you easier to understand.
L Stand up if you can. It helps your breathing.
F Try one warm up. I was starting to panic. |p
L Good. Say it once more, a little smoother. |p
"""),
 part("keys1", "Story 1 · The Lost Keys · Listen 🔑", "s37_keys", "F Story one. The lost keys. Just listen.\n" + full("F", KEYS) + """
L Oh, I have lived this story.
F To reach into means put your hand inside. To panic means feel sudden fear.
L And the lock is the part of the door where the key goes.
F Now repeat after me.
"""),
 part("keys2", "Story 1 · Repeat After Me 🔁", "s37_keys", story(KEYS) + "\nL Nice work. Notice weren't. It's short, with a quiet T. Say weren't there. |p\nF Now shadow it at natural speed. Speak along with Leo."),
 part("shadow", "Story 1 · Shadow It 🗣️", "s37_keys", full("L", KEYS) + "\nF Well done. If you kept up with half of it, that's a great start."),
 part("garden1", "Story 2 · The Tomato Plant · Listen 🍅", "s37_garden", "L Story two. My first tomato plant. Listen.\n" + full("L", GARDEN) + """
F Forty photos, Leo?
L It was a very photogenic leaf.
F I had no idea means I didn't know at all. Gave up means stopped trying.
L A packet is a small paper bag, here full of seeds.
F Now repeat after me.
"""),
 part("garden2", "Story 2 · Repeat After Me 🔁", "s37_garden", story(GARDEN) + "\nL Listen to almost gave up. The T in almost nearly disappears. |p\nF Ready for natural speed. Shadow along."),
 part("shadow", "Story 2 · Shadow It 🗣️", "s37_garden", full("F", GARDEN) + "\nL That was lovely. Your tomatoes are proud of you."),
 part("bike1", "Story 3 · The Kind Stranger · Listen 🚲", "s37_bike", "F Story three. The kind stranger. Close your eyes if you like, and listen.\n" + full("F", BIKE) + """
L That one is gentle.
F The chain is the metal loop that turns the wheel. Came off means it left its place.
L Slippery means hard to hold. Knelt is the past of kneel, to go down on your knees.
F The K is silent. Now repeat after me.
"""),
 part("bike2", "Story 3 · Repeat After Me 🔁", "s37_bike", story(BIKE) + "\nL Three silent or quiet sounds there. Knelt, thank him, and walked. Say, he knelt down. |p\nF Last shadow round. Let's go together."),
 part("shadow", "Story 3 · Shadow It 🗣️", "s37_bike", full("L", BIKE) + "\nF Beautiful. Three stories finished."),
 part("free", "Bonus · Make It Yours ✨", "s37_free", """
F Now the best part. Tell your own version.
L Use these starters. Last week, I.
F Your turn. Tell us about something you lost. Say two or three sentences. |p
L Great. Now something you tried for the first time. A few months ago, I. |p
F Lovely. And finally, someone who helped you. I was, and then someone. |p
L If you used the past tense, give yourself a star.
F If you mixed it up, say it again. The second time is always better.
F Try your best story once more, with more feeling. |p
L I felt that one from here.
"""),
 part("recap", "Wrap Up 🏆", "s37_intro", """
F Quick check. What means stopped trying? |p
L Gave up.
F What's a word for hard to hold? |p
L Slippery.
F What does I had no idea mean? |p
L I didn't know at all.
F Shadow one story each day this week, and listen to your own recording.
L More shadowing lessons are waiting at english dot fast furious markets dot com.
F Thanks for practicing with us. Bye!
L Bye! I'm going to check my door.
"""),
]
VOCAB = [
 ("reached into", "s37_keys", "/riːtʃt ˈɪntuː/", "put a hand inside"),
 ("panic", "s37_keys", "/ˈpænɪk/", "feel sudden fear"),
 ("lock", "s37_keys", "/lɑːk/", "where the key goes"),
 ("had no idea", "s37_garden", "/hæd noʊ aɪˈdɪə/", "did not know at all"),
 ("gave up", "s37_garden", "/ɡeɪv ʌp/", "stopped trying"),
 ("came off", "s37_bike", "/keɪm ɔːf/", "left its place"),
 ("slippery", "s37_bike", "/ˈslɪpəri/", "hard to hold"),
 ("knelt", "s37_bike", "/nelt/", "went down on the knees"),
]
