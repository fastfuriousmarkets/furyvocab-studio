# FuryVocab Weekend Special: Shadow With Me 5, three stories to repeat out loud (a power cut, a surprise cake, a lucky seat)
from pk import part
SCENES = {
 "s58_intro": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎧", 450, 70, 140), ("🗣️", 690, 80, 120), ("📖", 640, 250, 80)], "wave", "SHADOW WITH ME 5"),
 "s58_power": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🕯️", 460, 80, 130), ("🌃", 690, 100, 110), ("🔦", 640, 250, 80)], "speak", "STORY 1"),
 "s58_cake": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("🎂", 460, 80, 130), ("🎈", 690, 100, 110), ("🤫", 640, 250, 80)], "yay", "STORY 2"),
 "s58_seat": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🎟️", 460, 80, 130), ("🎭", 690, 100, 110), ("🍀", 640, 250, 80)], "think", "STORY 3"),
}
PARTS = [
 part("intro", "Welcome to Shadow With Me 5 🎧", "s58_intro", """
F Welcome to a weekend special on FuryVocab. It's Shadow With Me, number five.
L Shadowing means you repeat right after the speaker.
F Copy the sounds, the stress and the feeling.
L Today we have three short stories.
F First, listen to the story. Then repeat it line by line.
L Last, answer three questions out loud.
F Speak a little louder than you think you should.
L That's my rule for everything.
F Headphones on. Story one.
"""),
 part("power", "Story 1 · The Power Cut 🕯️", "s58_power", """
L Listen first.
L Last winter, the power went out during dinner.
L The whole street was dark, and the fridge stopped humming.
L I found a few candles in a drawer.
L My neighbor knocked on the door with a flashlight.
L We sat on the balcony and watched the stars.
L When the lights came back, we almost wished they hadn't.
F Power cut means no electricity. Almost wished means you nearly felt that way.
F Now repeat after me.
L Last winter, the power went out. |p
L The whole street was dark. |p
L I found a few candles in a drawer. |p
L My neighbor knocked on the door. |p
L We sat on the balcony and watched the stars. |p
L When the lights came back, we almost wished they hadn't. |p
F Three questions. When did the power go out? |p
L During dinner.
F Who knocked on the door? |p
L The neighbor.
F What do you do when the lights go out? |p
L Lovely answer.
"""),
 part("cake", "Story 2 · The Surprise Cake 🎂", "s58_cake", """
F Listen first.
F My sister had a birthday last Friday.
F We wanted to surprise her, so we hid in the kitchen.
F When she opened the door, everyone jumped out and shouted.
F She was so shocked that she dropped her bag.
F Then she saw the cake and burst out laughing.
F It said, happy birthday, in very crooked letters.
L Jumped out means appeared suddenly. Burst out laughing means started laughing very suddenly.
F Now repeat after me.
F My sister had a birthday last Friday. |p
F We wanted to surprise her. |p
F We hid in the kitchen. |p
F Everyone jumped out and shouted. |p
F She was so shocked that she dropped her bag. |p
F Then she saw the cake and burst out laughing. |p
F The letters were very crooked. |p
L Three questions. Where did they hide? |p
F In the kitchen.
L What did the sister drop? |p
F Her bag.
L Tell us about a surprise you had. |p
F Wonderful.
"""),
 part("seat", "Story 3 · The Lucky Seat 🍀", "s58_seat", """
L Listen first.
L I went to a concert with a ticket far from the stage.
L Before the show, an usher checked my ticket and smiled.
L He said there was a mistake, and he led me to the front row.
L I could not believe my luck.
L The singer waved at me during the first song.
L I still can't stop talking about it.
F Usher means a person who shows people to their seats. Front row is the seat closest to the stage.
F Now repeat after me.
L I went to a concert with a ticket far from the stage. |p
L An usher checked my ticket and smiled. |p
L He said there was a mistake. |p
L He led me to the front row. |p
L I could not believe my luck. |p
L The singer waved at me. |p
L I still can't stop talking about it. |p
F Three questions. Where was the first seat? |p
L Far from the stage.
F Who moved the speaker? |p
L An usher.
F Have you ever been lucky? Tell us. |p
L Delightful.
"""),
 part("words", "Words to Keep 📝", "s58_intro", """
F Let's keep the best words. Repeat each one.
L Power cut. |p
F Flashlight. |p
L Burst out laughing. |p
F Crooked. |p
L Usher. |p
F Front row. |p
L Can't stop. |p
F Now pick one story and retell it in your own words. You have a moment. |p
L Take another moment if you like. |p
F Retelling is where the words become yours.
"""),
 part("bye", "See You Next Time 👋", "s58_intro", """
F Great shadowing today.
L Tell us which story you liked in the comments.
F Come back tomorrow and repeat your favorite one without reading.
L You can practice more shadowing at english dot fast furious markets dot com.
F Thanks for listening.
L Bye! I'm keeping a candle in my drawer.
"""),
]
VOCAB = [
 ("power cut", "s58_power", "/ˈpaʊər kʌt/", "no electricity"),
 ("flashlight", "s58_power", "/ˈflæʃlaɪt/", "small light you hold"),
 ("jump out", "s58_cake", "/dʒʌmp aʊt/", "appear suddenly"),
 ("burst out laughing", "s58_cake", "/bɜːrst aʊt ˈlæfɪŋ/", "suddenly laugh"),
 ("crooked", "s58_cake", "/ˈkrʊkɪd/", "not straight"),
 ("usher", "s58_seat", "/ˈʌʃər/", "shows you your seat"),
 ("front row", "s58_seat", "/frʌnt roʊ/", "closest seats"),
]
