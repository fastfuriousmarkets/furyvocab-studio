# FuryVocab Weekend Special: Shadow With Me 4, three stories to repeat out loud (a rainy market, a first cooking class, a train nap)
from pk import part
SCENES = {
 "s51_intro": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎧", 450, 70, 140), ("🗣️", 690, 80, 120), ("📖", 640, 250, 80)], "wave", "SHADOW WITH ME 4"),
 "s51_market": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🌧️", 460, 80, 130), ("🍊", 690, 100, 110), ("☂️", 640, 250, 80)], "speak", "STORY 1"),
 "s51_class": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("👩‍🍳", 460, 80, 130), ("🥣", 690, 100, 110), ("🔥", 640, 250, 80)], "yay", "STORY 2"),
 "s51_train": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🚆", 460, 80, 130), ("😴", 690, 100, 110), ("🌄", 640, 250, 80)], "oops", "STORY 3"),
}
PARTS = [
 part("intro", "Welcome to Shadow With Me 4 🎧", "s51_intro", """
F Welcome to a weekend special on FuryVocab. It's Shadow With Me, number four.
L Shadowing means you repeat right after the speaker.
F Copy the sounds, the stress and the feeling.
L Today we have three short stories.
F First, listen to the story. Then repeat it line by line.
L Last, answer three questions out loud.
F Don't worry if you miss a word. Just catch the next one.
L I shadow my own stories. They are very dramatic.
F Headphones on. Story one.
"""),
 part("market", "Story 1 · The Rainy Market 🌧️", "s51_market", """
F Listen first.
F On Saturday I walked to the market to buy some oranges.
F Halfway there, it started to pour.
F I didn't have an umbrella, so I ran under a red roof.
F It belonged to an old man who sold flowers.
F He handed me a stool and a cup of tea.
F We talked until the rain stopped, and I forgot the oranges.
L Pour means rain very hard. Halfway means in the middle of the trip.
F Now repeat after me.
F On Saturday I walked to the market. |p
F Halfway there, it started to pour. |p
F I didn't have an umbrella. |p
F So I ran under a red roof. |p
F He handed me a stool and a cup of tea. |p
F We talked until the rain stopped. |p
F And I forgot the oranges. |p
L Three questions. What did the speaker want to buy? |p
F Some oranges.
L Who gave the speaker tea? |p
F An old man who sold flowers.
L What would you do in the rain? |p
F Nice answer.
"""),
 part("class", "Story 2 · My First Cooking Class 👩‍🍳", "s51_class", """
L Listen first.
L Last month I signed up for a cooking class.
L I was nervous because I can only make toast.
L The teacher asked us to make soup from scratch.
L I added salt, then I added it again by mistake.
L My partner laughed and poured in more water.
L We ended up with enough soup for the whole street.
F From scratch means starting with basic ingredients. Ended up means that was the final result.
L Now repeat after me.
L Last month I signed up for a cooking class. |p
L I was nervous because I can only make toast. |p
L We had to make soup from scratch. |p
L I added the salt twice by mistake. |p
L My partner laughed and poured in more water. |p
L We ended up with a lot of soup. |p
F Three questions. Why was Leo nervous? |p
L Because he can only make toast.
F What went wrong? |p
L Too much salt.
F Have you ever taken a class? Tell us. |p
L Wonderful.
"""),
 part("train", "Story 3 · The Long Nap 🚆", "s51_train", """
F Listen first.
F I got on the evening train after a very long day.
F I told myself I would only close my eyes for a minute.
F When I woke up, the lights were off and the seats were empty.
F A guard tapped me on the shoulder and smiled.
F She said we were at the last station, near the hills.
F The next train home was not until morning, so she called me a taxi.
L Tapped means touched lightly. Not until means only at that later time.
F Now repeat after me.
F I got on the train after a very long day. |p
F I would only close my eyes for a minute. |p
F When I woke up, the seats were empty. |p
F A guard tapped me on the shoulder. |p
F We were at the last station. |p
F The next train was not until morning. |p
F So she called me a taxi. |p
L Three questions. When did the speaker get on the train? |p
F In the evening.
L Who woke the speaker up? |p
F A guard.
L How did the speaker get home? |p
F By taxi. Very good.
"""),
 part("words", "Words to Keep 📝", "s51_intro", """
F Let's keep the best words. Repeat each one.
L Halfway. |p
F Pour. |p
L Nervous. |p
F From scratch. |p
L End up. |p
F Tap. |p
L Not until. |p
F Now pick one story and retell it in your own words. You have a moment. |p
L Take another moment if you like. |p
F Retelling is where the words become yours.
"""),
 part("bye", "See You Next Time 👋", "s51_intro", """
F Great shadowing today.
L Tell us which story you liked in the comments.
F Come back tomorrow and repeat your favorite one without reading.
L You can practice more shadowing at english dot fast furious markets dot com.
F Thanks for listening.
L Bye! I'm not taking the evening train.
"""),
]
VOCAB = [
 ("pour", "s51_market", "/pɔːr/", "rain very hard"),
 ("halfway", "s51_market", "/ˌhæfˈweɪ/", "in the middle"),
 ("from scratch", "s51_class", "/frʌm skrætʃ/", "from basic things"),
 ("end up", "s51_class", "/end ʌp/", "final result"),
 ("tap", "s51_train", "/tæp/", "touch lightly"),
 ("not until", "s51_train", "/nɑːt ənˈtɪl/", "only later"),
]
