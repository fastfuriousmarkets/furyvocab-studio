# FuryVocab Weekend Special: 30 Day Speaking Challenge check in, six speaking missions you do live
from pk import part
SCENES = {
 "s50_intro": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🏁", 450, 70, 140), ("📅", 690, 80, 120), ("🎤", 640, 250, 80)], "wave", "CHECK IN"),
 "s50_one": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🌅", 460, 80, 130), ("⏰", 690, 100, 110), ("☕", 640, 250, 80)], "speak", "MISSION 1"),
 "s50_two": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🪟", 460, 80, 130), ("👀", 690, 100, 110), ("🛋️", 640, 250, 80)], "point", "MISSION 2"),
 "s50_three": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("💭", 460, 80, 130), ("⚖️", 690, 100, 110), ("🤔", 640, 250, 80)], "think", "MISSION 3"),
 "s50_four": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("📖", 460, 80, 130), ("⏪", 690, 100, 110), ("😮", 640, 250, 80)], "oops", "MISSION 4"),
 "s50_five": (("#E6FFF4", "#F6FFFB", "#CFE7DC"), [("📞", 460, 80, 130), ("🙋", 690, 100, 110), ("🙂", 640, 250, 80)], "speak", "MISSION 5"),
 "s50_six": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("🔮", 460, 80, 130), ("🌟", 690, 100, 110), ("🎯", 640, 250, 80)], "yay", "MISSION 6"),
}
PARTS = [
 part("intro", "Welcome to the Check In 🏁", "s50_intro", """
F Welcome to a weekend special on FuryVocab. It's the thirty day speaking challenge check in.
L Some of you started weeks ago. Some of you start today.
F Both are perfect. No one is late here.
L I started three times. This is my favorite start so far.
F We have six missions. In each one, we show an example, then you speak.
L When you see your turn, talk out loud. Full sentences if you can.
F Don't stop to fix every mistake. Keep going.
L Give yourself one star for each mission.
F Glass of water, deep breath, and here we go.
"""),
 part("one", "Mission 1 · Your Morning in Five Sentences 🌅", "s50_one", """
F Mission one. Tell us your morning.
L Use first, then, after that, and finally.
F These words are called linkers. They connect your ideas.
L Example. First, my alarm rings and I ignore it.
F Then I drink a glass of water.
L After that, I get dressed in a hurry.
F In a hurry means very fast because there's little time.
L Finally, I leave the house and come back for my keys.
F Now you. Start with first. |p
L Keep going with then. |p
F After that. |p
L And finally. |p
F One star. You made a whole story.
"""),
 part("two", "Mission 2 · Describe What You See 👀", "s50_two", """
F Mission two. Look around you and describe it.
L Use there is for one thing and there are for more.
F Example. There is a small lamp next to my sofa.
L There are two cups on the table. One is mine, one is a mystery.
F Add a color and a place to each sentence.
L On the left, on the right, in the corner, behind me.
F In the corner means where two walls meet.
L Now you. Name one thing on your left. There is. |p
F Two things on your right. There are. |p
L One thing behind you. |p
F And your favorite thing in the room, with a reason. |p
L Star number two. I'm looking at your room in my head.
"""),
 part("three", "Mission 3 · Give Your Opinion 💭", "s50_three", """
F Mission three. Say what you think and why.
L Start with, I think, in my opinion, or, if you ask me.
F Then add because.
L And then give an example with for example.
F Here's the question. Is it better to study in the morning or at night?
L If you ask me, the morning is better, because my brain is fresh.
F Fresh here means rested and ready.
L For example, I remember new words better before breakfast.
F I disagree a little. I think night is calmer.
L That's a kind way to disagree.
F Now you. Morning or night? |p
L Say because and give one reason. |p
F Now an example. |p
L Disagree with me politely. I see your point, but. |p
F Three stars. Very good debate.
"""),
 part("four", "Mission 4 · Tell a Small Story ⏪", "s50_four", """
F Mission four. Something that happened to you. Use the past.
L Example. Yesterday, I went to the shop for milk.
F What did you buy?
L Bread, cheese, a plant and a hat.
F And the milk?
L I forgot the milk.
F Notice the past forms. Go, went. Buy, bought. Forget, forgot.
L Make it better with suddenly, luckily, and in the end.
F Luckily means it was good fortune.
L Now you. Where did you go? Yesterday, I went. |p
F What happened there? |p
L Add suddenly or luckily. |p
F How did it end? In the end. |p
L Four stars. I wanted to hear more.
"""),
 part("five", "Mission 5 · Make a Phone Call 📞", "s50_five", """
F Mission five. Call a library to ask about opening hours.
L No real library needed. I'll be the library.
F First greet. Hello, I'm calling to ask about your opening hours.
L We're open from nine to six, Monday to Saturday.
F Are you open on holidays?
L I'm afraid not.
F Is there anything I need to join?
L Just a photo ID and your address.
F Great, thanks for your help.
L You're welcome. Bye.
F Your turn. Say why you're calling. |p
L We're open from nine to six. Ask about holidays. |p
F Ask what you need to join. |p
L Now thank me and say goodbye. |p
F Five stars. Phones are less scary now.
"""),
 part("six", "Mission 6 · Your Next Goal 🌟", "s50_six", """
F Last mission. Talk about what comes next.
L Use I'm going to for a plan you already decided.
F Use I hope to for something you wish.
L Example. I'm going to read ten pages every week.
F I hope to have a real conversation with a visitor.
L To make it happen, I'll practice every morning.
F Make it happen means turn a wish into reality.
L Now you. I'm going to. |p
F I hope to. |p
L To make it happen, I'll. |p
F Six stars. You did the whole check in.
"""),
 part("shadow", "Shadowing · Say It With Us 🎧", "s50_six", """
F To finish, repeat after us. Copy the rhythm, not only the words.
L I speak a little every day. |p
F I don't need to be perfect. |p
L I can fix it next time. |p
F My voice is getting stronger. |p
L Slow is fine, stopping is not. |p
F I'm proud that I showed up. |p
L See you tomorrow. |p
F Beautiful. That's your sentence list for the week.
"""),
 part("bye", "See You Tomorrow 👋", "s50_intro", """
F Count your stars. Even one star means you spoke English today.
L Write your number in the comments.
F And come back to this episode in a week. Do it again and compare.
L You'll hear the difference.
F Daily speaking practice is at english dot fast furious markets dot com.
L Thanks for playing with us.
F See you next time.
L Bye! I'm going to buy milk.
"""),
]
VOCAB = [
 ("linker", "s50_one", "/ˈlɪŋkər/", "a word that connects ideas"),
 ("in a hurry", "s50_one", "/ɪn ə ˈhɝːi/", "very fast"),
 ("in the corner", "s50_two", "/ɪn ðə ˈkɔːrnər/", "where walls meet"),
 ("in my opinion", "s50_three", "/ɪn maɪ əˈpɪnjən/", "I think"),
 ("luckily", "s50_four", "/ˈlʌkɪli/", "by good fortune"),
 ("opening hours", "s50_five", "/ˈoʊpənɪŋ ˈaʊərz/", "when a place is open"),
 ("make it happen", "s50_six", "/meɪk ɪt ˈhæpən/", "turn a wish into reality"),
]
