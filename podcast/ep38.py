# FuryVocab Podcast Episode 38: Talk About Holidays and Celebrations in English
from pk import part
SCENES = {
 "p38_hello": ("ROOM", [("🎉", 460, 80, 130), ("🎄", 700, 80, 120), ("🕯️", 640, 240, 90)], "wave", "CELEBRATIONS"),
 "p38_prep": ("ROOM", [("🛍️", 460, 80, 130), ("🎀", 690, 100, 110), ("🧹", 640, 240, 90)], "point", "GETTING READY"),
 "p38_table": ("ROOM", [("🍲", 460, 80, 130), ("🥗", 690, 100, 110), ("🥂", 640, 240, 90)], "yay", None),
 "p38_trad": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🏮", 460, 80, 130), ("🎆", 690, 100, 110), ("👪", 640, 240, 90)], "speak", "TRADITIONS"),
 "p38_wish": (("#FFF1E0", "#FFF9F2", "#E8C9A8"), [("💌", 460, 80, 130), ("✨", 690, 100, 110), ("🤗", 640, 240, 90)], "yay", "GOOD WISHES"),
 "p38_quiet": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🛋️", 460, 80, 130), ("📚", 690, 100, 110), ("🍵", 640, 240, 90)], "think", None),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p38_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I'm wearing a paper hat, and I refuse to explain why.
F Today we talk about holidays and celebrations in English.
L Any celebration works. New Year, a harvest festival, a wedding, a birthday.
F We'll learn how to talk about getting ready, the food, family traditions and good wishes.
L And what to say if you just stay home and sleep.
F That counts too. When you hear your turn, pause and answer out loud.
L Let's celebrate.
"""),
 part("prep", "Part 1 · Getting Ready 🛍️", "p38_prep", """
F Before a big day, people are busy. We can say, we're getting ready for the holiday.
L Get ready means prepare.
F You can also say, I'm looking forward to it.
L To look forward to something means to feel happy about it before it comes.
F Careful. After look forward to, use a noun or the ing form. I'm looking forward to seeing you.
L Not, I'm looking forward to see you.
F Exactly. Now the jobs. We decorate the house.
L Decorate means add lights and pretty things.
F We wrap presents.
L Wrap means cover something with paper. I wrap presents like a bear wraps a sandwich.
F And we do a big clean before guests arrive.
L Guests are the people you invite.
F To invite is the verb. An invitation is the card or the message.
L We're having a few people over. Is that right?
F Perfect. To have people over means they visit your home.
F Your turn. How do you get ready? We usually. |p
L Nice. Clean first, then decorate, or you'll clean the glitter twice.
"""),
 part("table", "Part 2 · Food on the Table 🍲", "p38_table", """
F Food is often the heart of a celebration.
L And of my interest in it.
F We can say, the whole family gets together for a big meal.
L Get together means meet and spend time.
F Or, my grandmother makes her special soup.
L A special dish is one you only eat on certain days.
F If everyone brings something, it's a potluck.
L So nobody cooks alone, and there are somehow five salads.
F At the table, you can say, could you pass the bread, please?
L And when someone offers more, say, I'd love some, or, I'm fine for now, thank you.
F Compliment the cook. This turned out really well.
L Turned out means the result was.
F After the meal there are leftovers.
L Leftovers are the food that nobody ate. My favorite breakfast.
F Your turn. What food do you eat on your special day? We always eat. |p
L Now I'm hungry. Thank you for that.
"""),
 part("trad", "Part 3 · Family Traditions 🏮", "p38_trad", """
F A tradition is something people do again and again, often for many years.
L You can start with, in my family, we always.
F For example, in my family, we always watch the fireworks from the roof.
L Or, it's a tradition for us to call our relatives.
F Relatives are the people in your family, like aunts and cousins.
L We can also say, it's been passed down.
F Pass down means give from older people to younger people.
L My uncle passed down the tradition of falling asleep at eight.
F Very important culture. Another useful phrase is, I grew up with it.
L That means it was part of your childhood.
F If you celebrate something different, you might say, we don't really celebrate that, but we do something at spring time.
L Honest and friendly.
F And you can ask others, how do you usually celebrate?
L Great question. Everyone has a story.
F Your turn. Describe one tradition. In my family, we always. |p
L Lovely. Keep that sentence, you'll use it a lot.
"""),
 part("wish", "Part 4 · Good Wishes 💌", "p38_wish", """
F Now the phrases you say to people.
L Happy holidays is friendly and safe for everyone.
F Season's greetings is more formal, often on cards.
L Have a wonderful break means enjoy your days off.
F All the best for the new year means I hope good things happen to you.
L And when someone says it first, what do I answer?
F Say, thanks, you too. Or, same to you.
L Not just, yes.
F Never just yes. You can add, do you have any plans?
L Any plans is the easiest question in English small talk.
F For a birthday or anniversary, say, many happy returns, or simply, happy birthday.
L To toast means to raise your glass and say something kind.
F Here's to a great year.
L Here's to fewer alarm clocks.
F Your turn. Wish a friend something nice. I hope you have. |p
L Warm and natural. Your friend is smiling already.
"""),
 part("quiet", "Part 5 · A Quiet Holiday 🛋️", "p38_quiet", """
F Not everyone goes to a big party.
L Some of us love a quiet one.
F You can say, we're keeping it low key this year.
L Low key means simple and calm, not a big event.
F Or, I'm just going to relax and catch up on sleep.
L Catch up on means do something you missed.
F I'm catching up on sleep, on books and on cleaning.
L I'm catching up on snacks.
F Some people work during the holiday. You can say, I'm on duty, so we'll celebrate later.
L On duty means working at that time.
F And if you miss your family, say, I wish I could be there.
L Then call them. A short call can feel very big.
F Your turn. What would your perfect quiet day look like? I'd. |p
L That sounds wonderful. Can I come? Quietly.
"""),
 part("fix", "Quick Fixes 🔧", "p38_quiet", """
F People often slip on a few holiday sentences. Let's fix them.
L First one. I will celebrate with my family in my house.
F Natural English says, I'm celebrating at home with my family.
L For a plan that's already fixed, use am plus ing.
F Second. Yesterday was a very funny party.
L Funny means it made you laugh. For a good time, say, it was a really fun party.
F Third. I made a party.
L We say, I had a party, or, I threw a party.
F Throw a party sounds like a party flying through a window.
L It only means you organized it.
F Your turn. Say that you had a great time. It was. |p
L Fun, not funny. You've got it.
"""),
 part("practice", "Practice · A Chat About Plans 🎉", "p38_prep", """
F Now listen to a whole chat. Leo and I are talking before the break.
L Hey Fury, do you have any plans for the holiday?
F We're having a few people over. My cousins are coming.
L Oh nice. Are you cooking?
F We're doing a potluck, so everyone brings something.
L What are you going to make?
F My family's rice cakes. The recipe has been passed down for years.
L That sounds amazing. We're keeping it low key this year.
F Sometimes that's the best. Are you traveling?
L No. I'm going to catch up on sleep and call my relatives.
F Well, I hope you have a wonderful break.
L Same to you. Say hi to your cousins.
F Your turn. Leo asks about your plans. Answer with two sentences. We're. |p
L Now ask me back. How about. |p
F And end with a warm wish. |p
L That was a real conversation. Well done.
"""),
 part("recap", "Review and Quiz 📝", "p38_hello", """
F Quiz time. Answer before Leo does.
F What means feel happy about something before it comes? |p
L Look forward to it.
F What do we call food nobody ate at the meal? |p
L Leftovers.
F How do you say something goes from older people to younger people? |p
L It's passed down.
F What's a simple, calm celebration? |p
L A low key one.
F And what do you answer to happy holidays? |p
L Thanks, you too.
F Great work. This week, tell someone about one tradition from your life.
L Practice speaking with real audio at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! The paper hat stays.
"""),
]
VOCAB = [
 ("get ready", "p38_prep", "/ɡet ˈredi/", "prepare"),
 ("looking forward to", "p38_prep", "/ˈlʊkɪŋ ˈfɔːrwərd tuː/", "happy about something coming"),
 ("decorate", "p38_prep", "/ˈdekəreɪt/", "add lights and pretty things"),
 ("potluck", "p38_table", "/ˈpɑːtlʌk/", "everyone brings a dish"),
 ("leftovers", "p38_table", "/ˈleftoʊvərz/", "food nobody ate"),
 ("tradition", "p38_trad", "/trəˈdɪʃən/", "done again and again"),
 ("passed down", "p38_trad", "/pæst daʊn/", "given to younger people"),
 ("same to you", "p38_wish", "/seɪm tə juː/", "reply to a good wish"),
 ("low key", "p38_quiet", "/ˌloʊ ˈkiː/", "simple and calm"),
 ("catch up on", "p38_quiet", "/kætʃ ʌp ɑːn/", "do what you missed"),
]
