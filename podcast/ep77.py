# FuryVocab Podcast Episode 77: Talk About Your Best Friend in English (how you met, describe them, what you do together, a fight, staying in touch)
from pk import part
SCENES = {
 "p77_hello": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("👫", 460, 80, 130), ("💛", 690, 90, 110), ("🙂", 640, 240, 90)], "wave", "MY BEST FRIEND"),
 "p77_met": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🏫", 460, 80, 130), ("🤝", 690, 100, 110), ("📅", 640, 240, 90)], "think", "HOW WE MET"),
 "p77_describe": (("#E8F1FF", "#F7FAFF", "#CFD8E3"), [("😄", 460, 80, 130), ("🧠", 690, 100, 110), ("💬", 640, 240, 90)], "point", "DESCRIBE YOUR FRIEND"),
 "p77_together": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🍕", 460, 80, 130), ("🎮", 690, 100, 110), ("🚲", 640, 240, 90)], "yay", "THINGS WE DO"),
 "p77_fight": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("😤", 460, 80, 130), ("🙏", 690, 100, 110), ("🫂", 640, 240, 90)], "oops", "A SMALL FIGHT"),
 "p77_touch": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("📱", 460, 80, 130), ("✈️", 690, 100, 110), ("💌", 640, 240, 90)], "speak", "STAY IN TOUCH"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p77_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. And Fury is my best friend. Right, Fury?
F Most days. Today we talk about friends in English, and your best friend.
L People ask, tell me about your best friend, in tests and in real life.
F You'll learn how to say how you met, describe your friend, talk about what you do together, a small fight, and staying in touch.
L When I hear my turn, I pause and speak.
F Think of your best friend now. Ready?
"""),
 part("met", "Part 1 · How We Met 🤝", "p77_met", """
F Let's start with the story. How did you meet?
L We met at school when we were ten.
F We met at plus a place. Easy and clear.
L We sat next to each other in class.
F Next to each other means side by side.
L At first, we didn't like each other.
F At first means at the beginning.
L But we got along really well later.
F Get along means you have a good relationship.
L We've been friends for fifteen years.
F Have been friends for plus a time. Very natural.
L Your turn. Say how you met your best friend. We met. |p
F Lovely story. Now tell me more about them.
"""),
 part("describe", "Part 2 · Describe Your Friend 😄", "p77_describe", """
F Now describe your friend. Looks and personality.
L Personality means what a person is like inside.
F My best friend is funny and very kind.
L She's outgoing. She talks to everyone.
F Outgoing means friendly and likes meeting people.
L He's a bit shy at first.
F Shy means nervous with new people.
L She's always there for me.
F Always there for me means she helps when I need it.
L We have a lot in common.
F In common means you like the same things.
L We both love pizza and old movies.
F Your turn. Describe your friend with two words. My best friend is. |p
L Great words. I can see them already.
"""),
 part("together", "Part 3 · Things We Do Together 🍕", "p77_together", """
F What do you do together?
L We hang out on weekends.
F Hang out means spend free time together.
L We usually grab a coffee and talk for hours.
F Grab a coffee means get a quick coffee. Very casual.
L Sometimes we go on trips together.
F We cook dinner at her place.
L At her place means at her home.
F We play video games online.
L We laugh at the same silly things.
F That's the best part of a friendship.
L Your turn. Say what you do with your friend. We usually. |p
F Sounds fun. I want to join.
"""),
 part("fight", "Part 4 · A Small Fight 😤", "p77_fight", """
F Even best friends argue sometimes.
L Argue means talk in an angry way because you disagree.
F We had a fight about something small.
L He was two hours late for my party once.
F Oh no. Were you upset?
L Upset means sad and a bit angry. Yes, a little.
F How did you fix it?
L He apologized and we made up.
F Make up means become friends again after a fight.
L Now we laugh about it.
F Laugh about it means it's funny now.
L Your turn. Say how you fix a fight with a friend. We. |p
F Kind and honest. Good friend.
"""),
 part("touch", "Part 5 · Stay in Touch 📱", "p77_touch", """
F Sometimes friends live far away. Then you stay in touch.
L Stay in touch means keep talking to each other.
F She moved to another city last year.
L We text every day.
F Text means send messages on your phone.
L We video call every Sunday.
F We catch up once a month.
L Catch up means talk about all the news since last time.
F We lost touch for a while, but now we talk again.
L Lost touch means stopped talking for some time.
F Your turn. Say how you stay in touch with a friend. We. |p
L Great. Distance is not a problem.
"""),
 part("practice", "Practice · Tell Me About Your Best Friend 🎧", "p77_hello", """
F Now a full answer. Leo asks. I answer.
L Fury, tell me about your best friend.
F My best friend is Mia. We met at school when we were ten.
F She's outgoing and funny, and she's always there for me.
F We have a lot in common. We both love music.
F We hang out on weekends and grab a coffee.
F She moved away, but we text every day and catch up on Sundays.
L Great answer. Your turn. Say how you met. |p
F Now describe your friend. |p
F Now say what you do together. |p
L Wonderful. Now call your best friend and tell them.
"""),
 part("recap", "Wrap Up and Quiz 📝", "p77_hello", """
F Let's review. What does get along mean? |p
L Have a good relationship.
F What does outgoing mean? |p
L Friendly and likes meeting people.
F What does in common mean? |p
L You like the same things.
F What does hang out mean? |p
L Spend free time together.
F What does make up mean? |p
L Become friends again after a fight.
F What does catch up mean? |p
L Talk about all the news since last time.
F Excellent. Your challenge is to send your best friend one message in English today.
L Shadowing stories about people are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! Fury, you're still my best friend. Most days.
"""),
]
VOCAB = [
 ("get along", "p77_met", "/ɡet əˈlɔːŋ/", "have a good relationship"),
 ("personality", "p77_describe", "/ˌpɜːrsəˈnæləti/", "what a person is like"),
 ("outgoing", "p77_describe", "/ˈaʊtɡoʊɪŋ/", "friendly, likes people"),
 ("in common", "p77_describe", "/ɪn ˈkɑːmən/", "like the same things"),
 ("hang out", "p77_together", "/hæŋ aʊt/", "spend free time together"),
 ("make up", "p77_fight", "/meɪk ʌp/", "be friends again"),
 ("stay in touch", "p77_touch", "/steɪ ɪn tʌtʃ/", "keep talking"),
 ("catch up", "p77_touch", "/kætʃ ʌp/", "share the news"),
]
